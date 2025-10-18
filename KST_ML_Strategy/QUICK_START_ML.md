# 🤖 ML Strategy Optimizer - Quick Demo

**Fast version to test the concept (5 minutes)**

## What's Different:
- Tests 15 strategies (vs 150 in full version)
- 1 iteration (vs 3 iterations)
- Perfect for testing if it works!

## Run It:

```powershell
py ml_optimizer.py
```

It will:
1. ✅ Load your data from `data/BTCUSDT_backtest.csv`
2. ✅ Train ML model to predict trade success
3. ✅ Generate 50 random parameter combinations
4. ✅ Backtest each combination
5. ✅ Show top 10 performers
6. ✅ Save results to CSV

## Expected Output:

```
🤖 MACHINE LEARNING STRATEGY OPTIMIZER
================================================================================

📊 Loading data from data/BTCUSDT_backtest.csv...
✓ Loaded 43825 bars from 2020-01-01 to 2024-12-31

🧬 ITERATIVE OPTIMIZATION (Best on Best)
================================================================================

ITERATION 1/3
================================================================================

📚 Training ML Model...
  Training xgboost model...
  ✓ Model trained - Accuracy: 67.23%

🔧 Generating 50 parameter combinations...
✓ Generated 50 unique combinations

🚀 Running 50 backtests in parallel (1 workers)...
  Progress: 10/50 backtests completed...
  Progress: 20/50 backtests completed...
  Progress: 30/50 backtests completed...
  Progress: 40/50 backtests completed...
  Progress: 50/50 backtests completed...

✓ Completed 50 backtests!

💾 All results saved to: iteration_1_results.csv

================================================================================
🏆 TOP 5 PERFORMING STRATEGIES (by Sharpe Ratio)
================================================================================

#1 - Sharpe: 0.768 | Return: 0.75% | Win Rate: 80.0% | Trades: 5
    ML Threshold: 0.62 | Position Size: 0.10
    ROC: [10, 15, 20, 30]
    Max DD: -0.48% | Profit Factor: 10.98

#2 - Sharpe: 0.652 | Return: 0.65% | Win Rate: 75.0% | Trades: 8
    ML Threshold: 0.68 | Position Size: 0.15
    ROC: [8, 14, 22, 35]
    Max DD: -0.52% | Profit Factor: 8.45
...
```

## Files Created:

- `iteration_1_results.csv` - All 50 results
- `iteration_2_results.csv` - Refined results
- `iteration_3_results.csv` - Best on best
- `final_ml_optimization_results.csv` - Combined & sorted

## Pick Your Winner:

Open CSV in Excel, sort by:
- **sharpe** → Best risk-adjusted returns
- **return** → Highest profit
- **win_rate** → Most consistent

## Apply Best Strategy:

1. Note the parameters from #1 strategy
2. Update `params.json` with those values
3. Run: `py backtest_visual.py` to visualize

---

**Note:** With sample synthetic data, results won't be impressive. Use real historical data for meaningful results!
