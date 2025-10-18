# 🤖 ML Strategy Optimizer Guide

## What It Does

The ML optimizer runs **100+ strategies simultaneously** with different parameters and machine learning models to find the absolute best performing strategy.

### How It Works:

1. **Trains ML Model** - Learns to predict which trades will be profitable
2. **Generates 50-150 Variations** - Different KST parameters, ML thresholds, etc.
3. **Backtests All** - Tests every combination on your data
4. **Ranks Performance** - Sorts by Sharpe ratio (risk-adjusted returns)
5. **Iterates** - Takes best performers and refines them further
6. **Repeats** - "Best on best" approach finds optimal strategy

---

## 🚀 Quick Start

### Step 1: Install ML Libraries
```powershell
pip install scikit-learn xgboost
```

### Step 2: Run Optimizer
```powershell
py ml_optimizer.py
```

That's it! It will:
- Train ML models automatically
- Test 150 strategy variations (3 iterations × 50 each)
- Save results to CSV files
- Show you the top 10 performers

**Time:** 10-30 minutes depending on your data size

---

## 📊 What Gets Optimized

### KST Parameters:
- ROC periods (how fast to measure momentum)
- SMA smoothing (how much to filter noise)
- Signal period (crossover sensitivity)

### ML Settings:
- **ML Threshold** - Only trade if ML says >50-80% success chance
- Learns from patterns: momentum, volatility, price action

### Risk Management:
- Position size (5-20% of capital)
- Stop loss multiplier (1.5-3.0× ATR)
- Minimum holding period (anti-overtrading)

---

## 📈 Results You Get

### CSV Files Created:
1. **`iteration_1_results.csv`** - First 50 random strategies
2. **`iteration_2_results.csv`** - Refined around best from iteration 1
3. **`iteration_3_results.csv`** - Further refined (best on best)
4. **`final_ml_optimization_results.csv`** - All 150 results ranked

### Columns in CSV:
- **return** - Total profit %
- **sharpe** - Risk-adjusted return (higher = better)
- **max_drawdown** - Biggest loss % (lower = better)
- **win_rate** - % of winning trades
- **num_trades** - How many trades taken
- **ml_threshold** - ML confidence cutoff used
- **roc1, roc2, etc.** - All parameter values

---

## 🎯 How to Use Results

### Option 1: Auto-Apply Best Strategy
After optimization completes, the best parameters are shown. You can manually copy them to `params.json`

### Option 2: Analyze CSV
Open `final_ml_optimization_results.csv` in Excel:
- Sort by `sharpe` (best risk-adjusted returns)
- Sort by `return` (highest profit)
- Sort by `max_drawdown` (safest strategy)
- Filter by `num_trades` (enough data to trust?)

### Option 3: Compare Top 10
The console shows top 10 strategies with their parameters. Pick one that matches your risk tolerance.

---

## 💡 Understanding ML Threshold

**ML Threshold = 0.60** means:
- Only take trades if ML model says >60% chance of profit
- Lower threshold (0.50) = more trades, less selective
- Higher threshold (0.80) = fewer trades, very selective

**Trade-off:**
- High threshold = fewer but better trades
- Low threshold = more trades but lower quality

The optimizer finds the sweet spot!

---

## 🔬 Iterative Optimization Explained

### Iteration 1: Random Exploration
- Tests 50 completely random parameter combinations
- Finds what generally works

### Iteration 2: Refinement
- Takes the best strategy from iteration 1
- Creates 50 variations with small tweaks
- "What if we change ROC by ±2?"

### Iteration 3: Fine-Tuning
- Takes the best from iteration 2
- Even smaller tweaks
- Finds optimal sweet spot

This "best on best" approach is much faster than testing every possible combination!

---

## ⚙️ Advanced: Customize Optimizer

Edit `ml_optimizer.py` to change:

### More Iterations (slower but better):
```python
results = iterative_optimization(
    data,
    num_iterations=5,  # Change from 3 to 5
    strategies_per_iteration=100  # Change from 50 to 100
)
```

### Different ML Models:
The optimizer uses XGBoost by default. You can try:
- `'random_forest'` - Ensemble of decision trees
- `'gradient_boosting'` - Boosted trees
- `'logistic'` - Simple linear model

### Parallel Processing:
Currently runs sequentially (safe). For faster results, enable parallel:
```python
df_results = run_parallel_backtests(data, param_grid, model, scaler, max_workers=4)
```

---

## 📊 Example Output

```
🏆 TOP 5 PERFORMING STRATEGIES (by Sharpe Ratio)
================================================================================

#1 - Sharpe: 2.456 | Return: 45.23% | Win Rate: 68.5% | Trades: 127
    ML Threshold: 0.65 | Position Size: 0.15
    ROC: [8, 17, 24, 38]
    Max DD: -12.34% | Profit Factor: 2.87

#2 - Sharpe: 2.234 | Return: 38.91% | Win Rate: 71.2% | Trades: 89
    ML Threshold: 0.72 | Position Size: 0.10
    ROC: [10, 15, 22, 35]
    Max DD: -9.87% | Profit Factor: 3.12
...
```

---

## 🎓 Key Metrics Explained

### Sharpe Ratio
- **What:** Risk-adjusted return
- **Good:** > 1.0 (excellent > 2.0)
- **Formula:** (Return - Risk-free rate) / Volatility
- **Why:** Shows if returns justify the risk taken

### Sortino Ratio
- Like Sharpe but only penalizes downside volatility
- Better for asymmetric strategies

### Calmar Ratio
- Return / Max Drawdown
- Good for understanding risk of ruin

### Profit Factor
- Gross profit / Gross loss
- Should be > 1.5 for good strategies

### Win Rate
- % of profitable trades
- 60%+ is excellent (but not everything!)

---

## ⚠️ Important Notes

### Overfitting Warning
Testing 150+ strategies on the same data can lead to **overfitting** - finding strategies that work on past data but fail on future data.

**Solutions:**
1. Use **out-of-sample testing** (split data: 70% train, 30% test)
2. Prefer strategies with 50+ trades (more statistically significant)
3. Lower Sharpe ratio but more trades > Higher Sharpe with few trades
4. Forward test on new data before trading real money

### Sample Data Caution
The included sample data is synthetic random walk. Real results will differ!

**Get real data:**
- Download from Binance, TradingView, or your broker
- Place in `data/BTCUSDT_backtest.csv`
- Format: `time,open,high,low,close,volume`

---

## 🔄 Workflow Summary

1. **First Run:** `py ml_optimizer.py`
   - Uses default data
   - Tests 150 strategies
   - Saves results

2. **Analyze Results:** Open CSV files
   - Check top performers
   - Look for patterns
   - Choose strategy

3. **Apply Best:** Copy parameters to `params.json`

4. **Visual Backtest:** `py backtest_visual.py`
   - See equity curve
   - Verify performance
   - Check trade distribution

5. **Forward Test:** Test on new unseen data
   - Different time period
   - Different symbol
   - Paper trading

---

## 🚨 Troubleshooting

**"Import sklearn could not be resolved"**
```powershell
pip install scikit-learn xgboost
```

**"Not enough data for ML training"**
- Need at least 100 bars with complete indicator values
- Use longer historical data

**"Takes too long"**
- Reduce `strategies_per_iteration` from 50 to 20
- Reduce `num_iterations` from 3 to 2
- Use shorter data timeframe

**"All strategies have negative returns"**
- Check commission settings (too high?)
- Check stop loss (too tight?)
- Try different timeframe or symbol
- Sample data might not be suitable

---

## 📚 Next Steps

After finding your best strategy:

1. **Paper Trade** - Test with fake money for 1-2 months
2. **Walk-Forward** - Re-optimize every month with new data
3. **Monitor** - Track real performance vs backtest
4. **Adapt** - Markets change, strategies must too

---

**Remember:** Past performance ≠ Future results. Always test on new data before risking real capital!

Happy optimizing! 🚀
