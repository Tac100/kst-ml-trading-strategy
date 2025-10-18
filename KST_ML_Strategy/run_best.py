"""
IMPROVE BEST STRATEGY - Run this after optimizer!

Takes your best result and tests 100 variations.
Finds even better parameters.
"""

import pandas as pd
import numpy as np
import subprocess
import sys
import os
from datetime import datetime

def load_best_strategy():
    """Load the best strategy from previous run"""
    if os.path.exists('final_ml_optimization_results.csv'):
        df = pd.read_csv('final_ml_optimization_results.csv')
        if len(df) > 0:
            return df.iloc[0].to_dict()
    return None

def create_focused_optimizer(best_params):
    """Create a temporary optimizer focused on best params"""
    
    code = f'''
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ml_optimizer import *

def focused_optimization():
    """Run focused optimization around best parameters"""
    print("\\n" + "="*80)
    print("🎯 FOCUSED OPTIMIZATION - Improving Best Strategy")
    print("="*80)
    
    # Load data
    data = load_data()
    if data is None:
        return
    
    # Train ML model
    print("\\n📚 Training ML Model...")
    model, scaler, accuracy = train_ml_model(data, model_type='xgboost')
    
    if model is None:
        print("⚠ ML training failed")
        return
    
    print(f"✓ Model trained! Accuracy: {{accuracy*100:.1f}}%")
    
    # Best parameters from previous run
    best_params = {best_params}
    
    # Generate 100 variations around best
    print("\\n🔬 Generating 100 variations around best strategy...")
    param_grid = []
    
    for i in range(100):
        params = best_params.copy()
        
        # Small variations
        params['roc1'] = int(np.clip(params['roc1'] + np.random.randint(-2, 3), 5, 15))
        params['roc2'] = int(np.clip(params['roc2'] + np.random.randint(-3, 4), params['roc1'] + 2, 25))
        params['roc3'] = int(np.clip(params['roc3'] + np.random.randint(-3, 4), params['roc2'] + 2, 35))
        params['roc4'] = int(np.clip(params['roc4'] + np.random.randint(-5, 6), params['roc3'] + 2, 45))
        
        params['sma1'] = int(np.clip(params['sma1'] + np.random.randint(-2, 3), 5, 20))
        params['sma2'] = int(np.clip(params['sma2'] + np.random.randint(-2, 3), 5, 20))
        params['sma3'] = int(np.clip(params['sma3'] + np.random.randint(-2, 3), 5, 20))
        params['sma4'] = int(np.clip(params['sma4'] + np.random.randint(-3, 4), 10, 25))
        
        params['signal_period'] = int(np.clip(params['signal_period'] + np.random.randint(-2, 3), 5, 20))
        
        params['ml_threshold'] = float(np.clip(params['ml_threshold'] + np.random.uniform(-0.05, 0.05), 0.5, 0.85))
        params['position_size'] = float(np.clip(params['position_size'] + np.random.uniform(-0.03, 0.03), 0.05, 0.25))
        params['stop_loss_atr_mult'] = float(np.clip(params['stop_loss_atr_mult'] + np.random.uniform(-0.2, 0.2), 1.5, 3.5))
        
        params['use_ml'] = True
        param_grid.append(params)
    
    print(f"✓ Generated {{len(param_grid)}} variations")
    
    # Run backtests
    results_df = run_parallel_backtests(data, param_grid, model, scaler)
    
    # Display results
    print("\\n" + "="*80)
    print("🏆 TOP 10 IMPROVED STRATEGIES")
    print("="*80)
    display_top_results(results_df, top_n=10)
    
    # Save results
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f'improved_results_{{timestamp}}.csv'
    save_results(results_df, filename)
    
    # Also update final_best.csv with the absolute best
    best_ever = results_df.iloc[0]
    pd.DataFrame([best_ever]).to_csv('final_best.csv', index=False)
    
    print("\\n✅ IMPROVED OPTIMIZATION COMPLETE!")
    print(f"\\nResults saved to: {{filename}}")
    print("Best strategy saved to: final_best.csv")
    
    return results_df

if __name__ == "__main__":
    focused_optimization()
'''
    
    return code

def main():
    print("\n" + "="*60)
    print("IMPROVE BEST STRATEGY")
    print("="*60)
    
    # Load best strategy
    print("\nLoading your best strategy...")
    best_params = load_best_strategy()
    
    if best_params is None:
        print("\nNo previous results found!")
        print("\nRun this first: py run_optimizer.py")
        print("="*60)
        return
    
    print(f"\nFound best strategy:")
    print(f"  Sharpe: {best_params.get('sharpe', 0):.3f}")
    print(f"  Return: {best_params.get('return', 0):.2f}%")
    print(f"  Win Rate: {best_params.get('win_rate', 0):.1f}%")
    
    print("\nWill test 100 variations around this...")
    print("Takes about 10 minutes")
    print("="*60)
    
    # Create focused optimizer script
    optimizer_code = create_focused_optimizer(best_params)
    
    # Write to temp file
    with open('_temp_focused_optimizer.py', 'w') as f:
        f.write(optimizer_code)
    
    # Run it
    print("\nRunning focused optimization...")
    print("="*60 + "\n")
    
    result = subprocess.run([sys.executable, '_temp_focused_optimizer.py'])
    
    # Clean up
    if os.path.exists('_temp_focused_optimizer.py'):
        os.remove('_temp_focused_optimizer.py')
    
    if result.returncode == 0:
        print("\n" + "="*60)
        print("IMPROVEMENT COMPLETE!")
        print("="*60)
        print("\nOpening dashboard...")
        
        # Open dashboard
        subprocess.Popen([sys.executable, 'dashboard.py'])
        
        print("\nDashboard starting at: http://localhost:8050")
        print("\nYour improved strategy is ready!")
        print("  - Check final_best.csv for best parameters")
        print("  - Run 'py run_best.py' again to improve more")
        print("\n" + "="*60)
    else:
        print("\nImprovement failed!")
        print("Check error messages above.")

if __name__ == "__main__":
    main()
