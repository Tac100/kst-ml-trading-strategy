"""
SIMPLE OPTIMIZER - Just run this!

Finds best ML strategy from 300 tests.
Then opens dashboard to show results.
"""

import subprocess
import sys
import os

def main():
    print("\n" + "="*60)
    print("SIMPLE ML OPTIMIZER")
    print("="*60)
    print("\nThis will:")
    print("  1. Test 300 different ML strategies")
    print("  2. Find the best one")
    print("  3. Open dashboard to show results")
    print("\nTakes about 30 minutes")
    print("="*60)
    
    # Check if data exists
    if not os.path.exists('data/BTCUSDT_backtest.csv'):
        print("\nNo data found! Creating sample data...")
        subprocess.run([sys.executable, 'create_sample_data.py'])
        print("Sample data created!")
    
    # Run optimizer
    print("\nRunning optimizer...")
    print("="*60 + "\n")
    
    result = subprocess.run([sys.executable, 'ml_optimizer.py'])
    
    if result.returncode == 0:
        print("\n" + "="*60)
        print("OPTIMIZATION COMPLETE!")
        print("="*60)
        print("\nOpening dashboard...")
        
        # Open dashboard
        subprocess.Popen([sys.executable, 'dashboard.py'])
        
        print("\nDashboard starting at: http://localhost:8050")
        print("\nNext steps:")
        print("  1. Check dashboard for best strategy")
        print("  2. Run 'py run_best.py' to improve it")
        print("\n" + "="*60)
    else:
        print("\nOptimization failed!")
        print("Check error messages above.")

if __name__ == "__main__":
    main()
