#!/usr/bin/env python
"""
Exhaustive Grid Search Optimizer for KST NQ Strategy.
Tests ALL possible parameter combinations within the specified ranges.
This can take days/weeks to complete but ensures no combination is missed.
"""

import subprocess
import json
import os
import pandas as pd
from datetime import datetime, timedelta
import argparse
from pathlib import Path
import sys
from itertools import product
import time


class KSTGridSearchOptimizer:
    """Exhaustive grid search optimizer for KST strategy."""
    
    def __init__(self, project_dir: str, lean_cli_path: str = "lean"):
        """
        Initialize optimizer.
        
        Args:
            project_dir: Path to the LEAN project directory
            lean_cli_path: Path to LEAN CLI executable (default: "lean")
        """
        self.project_dir = Path(project_dir)
        self.lean_cli_path = lean_cli_path
        self.results = []
        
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
        
        # Resume support
        self.results_file = self.project_dir / 'grid_search_results.csv'
        self.checkpoint_file = self.project_dir / 'grid_search_checkpoint.json'
        
        # Statistics
        self.start_time = None
        self.total_combinations = 0
        self.completed_combinations = 0
        self.failed_combinations = 0
        self.best_sharpe = float('-inf')
        self.best_params = None
    
    def generate_parameter_grid(self, step_sizes: dict):
        """
        Generate all possible parameter combinations.
        
        Args:
            step_sizes: Dictionary with step size for each parameter
            
        Returns:
            List of parameter dictionaries
        """
        # Define ranges with steps
        roc1_values = list(range(5, 21, step_sizes.get('roc1', 1)))
        roc2_values = list(range(6, 31, step_sizes.get('roc2', 1)))
        roc3_values = list(range(7, 46, step_sizes.get('roc3', 1)))
        roc4_values = list(range(8, 91, step_sizes.get('roc4', 2)))
        
        sma_values = list(range(5, 61, step_sizes.get('sma', 2)))
        signal_values = list(range(5, 31, step_sizes.get('signal', 1)))
        cooldown_values = list(range(0, 201, step_sizes.get('cooldown', 10)))
        
        print("Generating parameter combinations...")
        print(f"  ROC1: {len(roc1_values)} values")
        print(f"  ROC2: {len(roc2_values)} values (filtered)")
        print(f"  ROC3: {len(roc3_values)} values (filtered)")
        print(f"  ROC4: {len(roc4_values)} values (filtered)")
        print(f"  SMA1-4: {len(sma_values)} values each")
        print(f"  Signal: {len(signal_values)} values")
        print(f"  Cooldown: {len(cooldown_values)} values")
        
        # Generate all combinations with constraints
        valid_combinations = []
        
        for roc1 in roc1_values:
            for roc2 in roc2_values:
                if roc2 <= roc1:  # Constraint: roc2 > roc1
                    continue
                    
                for roc3 in roc3_values:
                    if roc3 <= roc2:  # Constraint: roc3 > roc2
                        continue
                        
                    for roc4 in roc4_values:
                        if roc4 <= roc3:  # Constraint: roc4 > roc3
                            continue
                        
                        # All SMA combinations
                        for sma1, sma2, sma3, sma4 in product(sma_values, repeat=4):
                            for signal_len in signal_values:
                                for cooldown in cooldown_values:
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
                                    valid_combinations.append(params)
        
        return valid_combinations
    
    def generate_windows(self):
        """Generate walk-forward train/test windows."""
        windows = []
        current_start = self.overall_start
        
        while True:
            train_start = current_start
            train_end = train_start + timedelta(days=self.train_months * 30)
            test_start = train_end
            test_end = test_start + timedelta(days=self.test_months * 30)
            
            if test_end > self.overall_end:
                break
            
            windows.append((train_start, train_end, test_start, test_end))
            current_start = current_start + timedelta(days=self.step_months * 30)
        
        return windows
    
    def run_backtest(self, params: dict, start_date: datetime, end_date: datetime):
        """Run a single backtest with given parameters and date range."""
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
            cmd = [self.lean_cli_path, "backtest", str(self.project_dir)]
            result = subprocess.run(
                cmd,
                cwd=self.project_dir,
                env=env,
                capture_output=True,
                text=True,
                timeout=300
            )
            
            if result.returncode != 0:
                return None
            
            results_file = self.project_dir / 'results' / 'summary.json'
            if not results_file.exists():
                return None
            
            with open(results_file, 'r') as f:
                results = json.load(f)
            
            return results.get('Performance', {})
            
        except (subprocess.TimeoutExpired, Exception):
            return None
    
    def test_combination(self, combo_num: int, params: dict, windows: list):
        """Test a single parameter combination across all windows."""
        print(f"\n[{combo_num}/{self.total_combinations}] Testing combination:")
        print(f"  ROC=[{params['roc1']},{params['roc2']},{params['roc3']},{params['roc4']}] "
              f"SMA=[{params['sma1']},{params['sma2']},{params['sma3']},{params['sma4']}] "
              f"Signal={params['signal_len']} Cooldown={params['cooldown']}")
        
        test_sharpes = []
        test_returns = []
        test_drawdowns = []
        total_trades = 0
        
        # Run backtests for each test window
        for i, (train_start, train_end, test_start, test_end) in enumerate(windows):
            results = self.run_backtest(params, test_start, test_end)
            
            if results is None:
                continue
            
            sharpe = results.get('Sharpe', 0)
            trades = results.get('Trades', 0)
            ret = results.get('TotalReturn', 0)
            dd = results.get('MaxDrawdown', 0)
            
            # Penalize if too few trades
            if trades < self.min_trades_per_window:
                sharpe = self.penalty_sharpe
            
            test_sharpes.append(sharpe)
            test_returns.append(ret)
            test_drawdowns.append(dd)
            total_trades += trades
        
        # Calculate aggregate metrics
        if not test_sharpes:
            mean_sharpe = self.penalty_sharpe
            mean_return = 0
            mean_dd = 1
        else:
            mean_sharpe = sum(test_sharpes) / len(test_sharpes)
            mean_return = sum(test_returns) / len(test_returns)
            mean_dd = sum(test_drawdowns) / len(test_drawdowns)
        
        # Calculate additional metrics
        avg_trades_per_window = total_trades / len(windows) if windows else 0
        consistency = sum(1 for s in test_sharpes if s > 0) / len(test_sharpes) if test_sharpes else 0
        
        print(f"  Mean OOS Sharpe: {mean_sharpe:.3f}")
        print(f"  Mean Return: {mean_return:.2%}")
        print(f"  Mean Drawdown: {mean_dd:.2%}")
        print(f"  Avg Trades/Window: {avg_trades_per_window:.1f}")
        print(f"  Consistency: {consistency:.0%}")
        
        # Update best
        if mean_sharpe > self.best_sharpe:
            self.best_sharpe = mean_sharpe
            self.best_params = params.copy()
            print(f"  🎉 NEW BEST! Sharpe: {mean_sharpe:.3f}")
        
        # Store results
        result_row = {
            'combination': combo_num,
            'mean_oos_sharpe': mean_sharpe,
            'mean_return': mean_return,
            'mean_drawdown': mean_dd,
            'avg_trades_per_window': avg_trades_per_window,
            'consistency': consistency,
            'windows_tested': len(test_sharpes),
            **params
        }
        
        return result_row
    
    def save_checkpoint(self, combo_num: int):
        """Save progress checkpoint."""
        checkpoint = {
            'combination': combo_num,
            'completed': self.completed_combinations,
            'failed': self.failed_combinations,
            'best_sharpe': self.best_sharpe,
            'best_params': self.best_params,
            'timestamp': datetime.now().isoformat()
        }
        
        with open(self.checkpoint_file, 'w') as f:
            json.dump(checkpoint, f, indent=2)
    
    def load_checkpoint(self):
        """Load progress checkpoint."""
        if self.checkpoint_file.exists():
            with open(self.checkpoint_file, 'r') as f:
                return json.load(f)
        return None
    
    def save_results(self):
        """Save results to CSV (incremental)."""
        if self.results:
            df = pd.DataFrame(self.results)
            df = df.sort_values('mean_oos_sharpe', ascending=False)
            df.to_csv(self.results_file, index=False)
    
    def run_grid_search(self, step_sizes: dict, resume: bool = True, save_every: int = 10):
        """
        Run exhaustive grid search.
        
        Args:
            step_sizes: Dictionary with step size for each parameter
            resume: Whether to resume from checkpoint
            save_every: Save results every N combinations
        """
        self.start_time = time.time()
        
        # Generate all combinations
        combinations = self.generate_parameter_grid(step_sizes)
        self.total_combinations = len(combinations)
        
        print(f"\n{'='*80}")
        print(f"EXHAUSTIVE GRID SEARCH")
        print(f"{'='*80}")
        print(f"Total combinations to test: {self.total_combinations:,}")
        print(f"Estimated time: {self.total_combinations * 2 / 60:.1f} - {self.total_combinations * 5 / 60:.1f} hours")
        print(f"{'='*80}\n")
        
        # Check for resume
        start_index = 0
        if resume:
            checkpoint = self.load_checkpoint()
            if checkpoint:
                start_index = checkpoint['combination']
                self.completed_combinations = checkpoint['completed']
                self.failed_combinations = checkpoint['failed']
                self.best_sharpe = checkpoint.get('best_sharpe', float('-inf'))
                self.best_params = checkpoint.get('best_params')
                print(f"📂 Resuming from combination {start_index}/{self.total_combinations}")
                print(f"   Completed: {self.completed_combinations}, Failed: {self.failed_combinations}")
                print(f"   Current best Sharpe: {self.best_sharpe:.3f}\n")
                
                # Load existing results
                if self.results_file.exists():
                    existing_df = pd.read_csv(self.results_file)
                    self.results = existing_df.to_dict('records')
        
        # Generate windows once
        windows = self.generate_windows()
        print(f"Testing across {len(windows)} walk-forward windows\n")
        
        # Process combinations
        for i in range(start_index, self.total_combinations):
            combo_num = i + 1
            params = combinations[i]
            
            try:
                result = self.test_combination(combo_num, params, windows)
                
                if result:
                    self.results.append(result)
                    self.completed_combinations += 1
                else:
                    self.failed_combinations += 1
                
                # Save periodically
                if combo_num % save_every == 0:
                    self.save_results()
                    self.save_checkpoint(combo_num)
                    self.print_status()
                
            except KeyboardInterrupt:
                print("\n\n⚠️  Interrupted by user. Saving progress...")
                self.save_results()
                self.save_checkpoint(combo_num)
                print("✓ Progress saved. Resume with --resume flag.")
                sys.exit(0)
                
            except Exception as e:
                print(f"  ✗ Error: {str(e)}")
                self.failed_combinations += 1
        
        # Final save
        self.save_results()
        self.print_final_summary()
    
    def print_status(self):
        """Print current optimization status."""
        elapsed = time.time() - self.start_time
        rate = self.completed_combinations / elapsed if elapsed > 0 else 0
        remaining = (self.total_combinations - self.completed_combinations) / rate if rate > 0 else 0
        
        print(f"\n{'='*80}")
        print(f"PROGRESS UPDATE")
        print(f"{'='*80}")
        print(f"Completed: {self.completed_combinations}/{self.total_combinations} "
              f"({100*self.completed_combinations/self.total_combinations:.1f}%)")
        print(f"Failed: {self.failed_combinations}")
        print(f"Elapsed: {elapsed/3600:.1f} hours")
        print(f"Rate: {rate*60:.1f} combinations/minute")
        print(f"ETA: {remaining/3600:.1f} hours")
        print(f"Best Sharpe so far: {self.best_sharpe:.3f}")
        if self.best_params:
            print(f"Best params: ROC=[{self.best_params['roc1']},{self.best_params['roc2']},"
                  f"{self.best_params['roc3']},{self.best_params['roc4']}] "
                  f"SMA=[{self.best_params['sma1']},{self.best_params['sma2']},"
                  f"{self.best_params['sma3']},{self.best_params['sma4']}] "
                  f"Signal={self.best_params['signal_len']} Cooldown={self.best_params['cooldown']}")
        print(f"{'='*80}\n")
    
    def print_final_summary(self):
        """Print final optimization summary."""
        elapsed = time.time() - self.start_time
        
        print(f"\n{'='*80}")
        print(f"GRID SEARCH COMPLETE!")
        print(f"{'='*80}")
        print(f"Total combinations tested: {self.completed_combinations:,}")
        print(f"Failed: {self.failed_combinations:,}")
        print(f"Total time: {elapsed/3600:.2f} hours")
        print(f"Average rate: {self.completed_combinations/(elapsed/60):.1f} combinations/minute")
        print(f"\nBest mean OOS Sharpe: {self.best_sharpe:.3f}")
        print(f"\nBest parameters:")
        for key, value in self.best_params.items():
            print(f"  {key}: {value}")
        print(f"\nResults saved to: {self.results_file}")
        print(f"{'='*80}\n")
        
        # Show top 10
        if self.results:
            df = pd.DataFrame(self.results)
            df = df.sort_values('mean_oos_sharpe', ascending=False)
            print("Top 10 parameter sets:")
            print(df.head(10)[['mean_oos_sharpe', 'mean_return', 'mean_drawdown', 
                               'roc1', 'roc2', 'roc3', 'roc4', 
                               'sma1', 'sma2', 'sma3', 'sma4', 
                               'signal_len', 'cooldown']].to_string(index=False))


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(description='Exhaustive grid search for KST NQ strategy')
    parser.add_argument('--project-dir', type=str, default='.',
                       help='Project directory (default: current directory)')
    parser.add_argument('--lean-cli', type=str, default='lean',
                       help='Path to LEAN CLI (default: lean)')
    parser.add_argument('--resume', action='store_true',
                       help='Resume from last checkpoint')
    parser.add_argument('--save-every', type=int, default=10,
                       help='Save results every N combinations (default: 10)')
    
    # Step size controls
    parser.add_argument('--roc1-step', type=int, default=1, help='ROC1 step size (default: 1)')
    parser.add_argument('--roc2-step', type=int, default=1, help='ROC2 step size (default: 1)')
    parser.add_argument('--roc3-step', type=int, default=2, help='ROC3 step size (default: 2)')
    parser.add_argument('--roc4-step', type=int, default=5, help='ROC4 step size (default: 5)')
    parser.add_argument('--sma-step', type=int, default=2, help='SMA step size (default: 2)')
    parser.add_argument('--signal-step', type=int, default=2, help='Signal step size (default: 2)')
    parser.add_argument('--cooldown-step', type=int, default=10, help='Cooldown step size (default: 10)')
    
    args = parser.parse_args()
    
    # Resolve project directory
    project_dir = Path(args.project_dir).resolve()
    if not project_dir.exists():
        print(f"Error: Project directory not found: {project_dir}")
        sys.exit(1)
    
    # Step sizes
    step_sizes = {
        'roc1': args.roc1_step,
        'roc2': args.roc2_step,
        'roc3': args.roc3_step,
        'roc4': args.roc4_step,
        'sma': args.sma_step,
        'signal': args.signal_step,
        'cooldown': args.cooldown_step
    }
    
    # Create optimizer
    optimizer = KSTGridSearchOptimizer(
        project_dir=str(project_dir),
        lean_cli_path=args.lean_cli
    )
    
    # Run grid search
    optimizer.run_grid_search(
        step_sizes=step_sizes,
        resume=args.resume,
        save_every=args.save_every
    )


if __name__ == '__main__':
    main()
