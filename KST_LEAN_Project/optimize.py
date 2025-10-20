#!/usr/bin/env python
"""
Optuna-based walk-forward optimization for KST NQ strategy.
Maximizes out-of-sample Sharpe ratio across multiple test windows.

Features:
- Real-time Optuna Dashboard visualization
- Automatic pause/resume with SQLite storage
- Walk-forward validation
"""

import optuna
from optuna.storages import RDBStorage
import subprocess
import json
import os
import pandas as pd
from datetime import datetime, timedelta
import argparse
from pathlib import Path
import sys


class KSTOptimizer:
    """Optimizer for KST strategy using walk-forward analysis."""
    
    def __init__(self, project_dir: str, lean_cli_path: str = "lean", 
                 storage_file: str = "optuna_study.db"):
        """
        Initialize optimizer.
        
        Args:
            project_dir: Path to the LEAN project directory
            lean_cli_path: Path to LEAN CLI executable (default: "lean")
            storage_file: SQLite database file for persistence (default: "optuna_study.db")
        """
        self.project_dir = Path(project_dir)
        self.lean_cli_path = lean_cli_path
        self.results = []
        
        # Setup persistent storage for pause/resume
        self.storage_file = self.project_dir / storage_file
        self.storage = RDBStorage(
            url=f"sqlite:///{self.storage_file}",
            heartbeat_interval=60,
            grace_period=120
        )
        
        # Walk-forward parameters
        self.train_months = 24  # 24 months for training
        self.test_months = 6    # 6 months for testing
        self.step_months = 6    # Roll forward by 6 months
        
        # Overall backtest period
        self.overall_start = datetime(2020, 1, 1)
        self.overall_end = datetime.now()
        
        # Minimum trades per window to avoid overfitting
        self.min_trades_per_window = 20
        self.penalty_sharpe = -0.25
    
    def generate_windows(self):
        """
        Generate walk-forward train/test windows.
        
        Returns:
            List of tuples: [(train_start, train_end, test_start, test_end), ...]
        """
        windows = []
        current_start = self.overall_start
        
        while True:
            train_start = current_start
            train_end = train_start + timedelta(days=self.train_months * 30)
            test_start = train_end
            test_end = test_start + timedelta(days=self.test_months * 30)
            
            # Stop if test window exceeds overall end date
            if test_end > self.overall_end:
                break
            
            windows.append((train_start, train_end, test_start, test_end))
            
            # Roll forward
            current_start = current_start + timedelta(days=self.step_months * 30)
        
        return windows
    
    def run_backtest(self, params: dict, start_date: datetime, end_date: datetime):
        """
        Run a single backtest with given parameters and date range.
        
        Args:
            params: Dictionary of strategy parameters
            start_date: Backtest start date
            end_date: Backtest end date
            
        Returns:
            Dictionary with performance metrics or None on failure
        """
        # Set environment variables for parameters
        env = os.environ.copy()
        env['START_DATE'] = start_date.strftime('%Y-%m-%d')
        env['END_DATE'] = end_date.strftime('%Y-%m-%d')
        env['ROC1'] = str(params['roc1'])
        env['ROC2'] = str(params['roc2'])
        env['ROC3'] = str(params['roc3'])
        env['ROC4'] = str(params['roc4'])
        env['SMA1'] = str(params['sma1'])
        env['SMA2'] = str(params['sma2'])
        env['SMA3'] = str(params['sma3'])
        env['SMA4'] = str(params['sma4'])
        env['SIGNAL_LEN'] = str(params['signal_len'])
        env['COOLDOWN'] = str(params['cooldown'])
        
        try:
            # Run LEAN backtest
            cmd = [self.lean_cli_path, "backtest", str(self.project_dir)]
            result = subprocess.run(
                cmd,
                cwd=self.project_dir,
                env=env,
                capture_output=True,
                text=True,
                timeout=300  # 5 minute timeout
            )
            
            # Check for errors
            if result.returncode != 0:
                print(f"Backtest failed: {result.stderr}")
                return None
            
            # Parse results
            results_file = self.project_dir / 'results' / 'summary.json'
            if not results_file.exists():
                print(f"Results file not found: {results_file}")
                return None
            
            with open(results_file, 'r') as f:
                results = json.load(f)
            
            return results.get('Performance', {})
            
        except subprocess.TimeoutExpired:
            print(f"Backtest timeout for period {start_date} to {end_date}")
            return None
        except Exception as e:
            print(f"Error running backtest: {str(e)}")
            return None
    
    def objective(self, trial: optuna.Trial):
        """
        Optuna objective function.
        
        Args:
            trial: Optuna trial object
            
        Returns:
            Mean out-of-sample Sharpe ratio (to maximize)
        """
        # Suggest parameters within valid ranges
        roc1 = trial.suggest_int('roc1', 5, 20)
        roc2 = trial.suggest_int('roc2', roc1 + 1, 30)
        roc3 = trial.suggest_int('roc3', roc2 + 1, 45)
        roc4 = trial.suggest_int('roc4', roc3 + 1, 90)
        
        sma1 = trial.suggest_int('sma1', 5, 60)
        sma2 = trial.suggest_int('sma2', 5, 60)
        sma3 = trial.suggest_int('sma3', 5, 60)
        sma4 = trial.suggest_int('sma4', 5, 60)
        
        signal_len = trial.suggest_int('signal_len', 5, 30)
        cooldown = trial.suggest_int('cooldown', 0, 200)
        
        params = {
            'roc1': roc1,
            'roc2': roc2,
            'roc3': roc3,
            'roc4': roc4,
            'sma1': sma1,
            'sma2': sma2,
            'sma3': sma3,
            'sma4': sma4,
            'signal_len': signal_len,
            'cooldown': cooldown
        }
        
        # Generate walk-forward windows
        windows = self.generate_windows()
        
        if not windows:
            print("No valid windows generated")
            return self.penalty_sharpe
        
        print(f"\nTrial {trial.number}: Testing {len(windows)} windows")
        print(f"Parameters: ROC=[{roc1},{roc2},{roc3},{roc4}], "
              f"SMA=[{sma1},{sma2},{sma3},{sma4}], "
              f"Signal={signal_len}, Cooldown={cooldown}")
        
        test_sharpes = []
        
        # Run backtests for each test window
        for i, (train_start, train_end, test_start, test_end) in enumerate(windows):
            print(f"  Window {i+1}/{len(windows)}: Test {test_start.date()} to {test_end.date()}")
            
            # Run backtest on test period
            results = self.run_backtest(params, test_start, test_end)
            
            if results is None:
                print(f"    Failed")
                continue
            
            sharpe = results.get('Sharpe', 0)
            trades = results.get('Trades', 0)
            
            print(f"    Sharpe: {sharpe:.3f}, Trades: {trades}")
            
            # Penalize if too few trades
            if trades < self.min_trades_per_window:
                sharpe = self.penalty_sharpe
                print(f"    Penalized: Too few trades ({trades} < {self.min_trades_per_window})")
            
            test_sharpes.append(sharpe)
        
        # Calculate mean OOS Sharpe
        if not test_sharpes:
            mean_sharpe = self.penalty_sharpe
        else:
            mean_sharpe = sum(test_sharpes) / len(test_sharpes)
        
        print(f"  Mean OOS Sharpe: {mean_sharpe:.3f}\n")
        
        # Store results
        trial_result = {
            'trial': trial.number,
            'mean_oos_sharpe': mean_sharpe,
            'windows_tested': len(test_sharpes),
            **params
        }
        self.results.append(trial_result)
        
        return mean_sharpe
    
    def optimize(self, n_trials: int = 50, study_name: str = "kst_nq_optimization"):
        """
        Run optimization with real-time dashboard and pause/resume support.
        
        Args:
            n_trials: Number of optimization trials
            study_name: Name for the Optuna study
            
        The study is automatically saved to SQLite after each trial.
        You can stop (Ctrl+C) at any time and resume later by running again.
        """
        print("="*80)
        print("OPTUNA OPTIMIZATION WITH REAL-TIME DASHBOARD")
        print("="*80)
        print(f"\nStudy: {study_name}")
        print(f"Storage: {self.storage_file}")
        print(f"Trials: {n_trials}")
        print(f"Walk-forward: {self.train_months}m train / {self.test_months}m test, "
              f"rolling {self.step_months}m")
        print(f"Period: {self.overall_start.date()} to {self.overall_end.date()}")
        print("\n" + "="*80)
        print("DASHBOARD INSTRUCTIONS:")
        print("="*80)
        print("\n1. Open your browser to: http://localhost:8080")
        print("2. Watch real-time optimization progress")
        print("3. Press Ctrl+C at ANY TIME to pause")
        print("4. Your progress is AUTO-SAVED after each trial")
        print("5. Run this script again to RESUME from where you stopped")
        print("\n" + "="*80 + "\n")
        
        # Create or load study with persistent storage
        try:
            study = optuna.load_study(
                study_name=study_name,
                storage=self.storage
            )
            completed = len([t for t in study.trials if t.state == optuna.trial.TrialState.COMPLETE])
            print(f"📂 RESUMING existing study: {completed} trials already completed")
            if completed >= n_trials:
                print(f"✅ Study already has {completed} trials (target: {n_trials})")
                print("Increase --trials if you want more optimization")
                return study
        except KeyError:
            print("🆕 Creating NEW study")
            study = optuna.create_study(
                direction='maximize',
                study_name=study_name,
                storage=self.storage,
                sampler=optuna.samplers.TPESampler(seed=42),
                load_if_exists=False
            )
        
        print("\n🚀 Starting optimization...")
        print("💡 TIP: Start the dashboard with: optuna-dashboard sqlite:///" + str(self.storage_file))
        print("\n" + "="*80 + "\n")
        
        # Run optimization (auto-saves after each trial)
        try:
            study.optimize(
                self.objective, 
                n_trials=n_trials - len(study.trials),
                n_jobs=1,
                show_progress_bar=True
            )
        except KeyboardInterrupt:
            print("\n\n" + "="*80)
            print("⏸️  OPTIMIZATION PAUSED BY USER")
            print("="*80)
            completed = len([t for t in study.trials if t.state == optuna.trial.TrialState.COMPLETE])
            print(f"\n✅ Progress saved: {completed}/{n_trials} trials completed")
            print(f"📂 Database: {self.storage_file}")
            print("\n💡 To resume: Run this script again")
            print("💡 To view results: optuna-dashboard sqlite:///" + str(self.storage_file))
            print("\n" + "="*80 + "\n")
            return study
        
        # Print best results
        print("\n" + "="*80)
        print("✅ OPTIMIZATION COMPLETE")
        print("="*80)
        
        completed = len([t for t in study.trials if t.state == optuna.trial.TrialState.COMPLETE])
        print(f"\nCompleted trials: {completed}/{n_trials}")
        print(f"Best trial: #{study.best_trial.number}")
        print(f"Best mean OOS Sharpe: {study.best_value:.3f}")
        print("\nBest parameters:")
        for key, value in study.best_params.items():
            print(f"  {key}: {value}")
        
        print(f"\n💡 View dashboard: optuna-dashboard sqlite:///{self.storage_file}")
        
        # Save results
        self.save_results(study)
        
        return study
    
    def save_results(self, study):
        """Save optimization results to CSV.
        
        Args:
            study: Optuna study object with completed trials
        """
        # Extract all completed trials
        trials_data = []
        for trial in study.trials:
            if trial.state == optuna.trial.TrialState.COMPLETE:
                trial_data = {
                    'trial': trial.number,
                    'mean_oos_sharpe': trial.value,
                    **trial.params
                }
                trials_data.append(trial_data)
        
        if not trials_data:
            print("No completed trials to save")
            return
        
        df = pd.DataFrame(trials_data)
        df = df.sort_values('mean_oos_sharpe', ascending=False)
        
        output_file = self.project_dir / 'optuna_results.csv'
        df.to_csv(output_file, index=False)
        
        print(f"\n📊 Results saved to: {output_file}")
        print(f"\n🏆 Top 10 parameter sets:")
        print(df.head(10).to_string(index=False))


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(description='Optimize KST NQ strategy')
    parser.add_argument('--trials', type=int, default=50,
                       help='Number of optimization trials (default: 50)')
    parser.add_argument('--project-dir', type=str,
                       default='.',
                       help='Project directory (default: current directory)')
    parser.add_argument('--lean-cli', type=str, default='lean',
                       help='Path to LEAN CLI (default: lean)')
    
    args = parser.parse_args()
    
    # Resolve project directory
    project_dir = Path(args.project_dir).resolve()
    if not project_dir.exists():
        print(f"Error: Project directory not found: {project_dir}")
        sys.exit(1)
    
    # Create optimizer
    optimizer = KSTOptimizer(
        project_dir=str(project_dir),
        lean_cli_path=args.lean_cli
    )
    
    # Run optimization
    optimizer.optimize(n_trials=args.trials)


if __name__ == '__main__':
    main()
