# 🎨 Dashboard User Guide

## Beautiful ML Strategy Dashboard with Black Background

This dashboard shows you the results of your ML optimization in a gorgeous dark-themed interface.

---

## 🚀 Quick Start

### Step 1: Install Dashboard Libraries
```bash
py -m pip install dash plotly
```

### Step 2: Run ML Optimizer (if you haven't)
```bash
py ml_optimizer.py
```
This creates the results file that the dashboard needs.

### Step 3: Launch Dashboard
```bash
py dashboard.py
```

### Step 4: Open Browser
The dashboard automatically opens at: **http://localhost:8050**

---

## 📊 Dashboard Pages

### 1. 📈 Equity Curves (Main View)
**What you see:**
- **RED line**: Your best performing strategy (most prominent)
- **Grey transparent lines**: 100+ other strategies you tested
- Black background for easy viewing
- Interactive zoom, pan, hover for details

**Why this is useful:**
- See at a glance how your best strategy compares to others
- Identify if your winner is consistently better or just lucky
- Spot volatility patterns and drawdown periods

**Example:**
```
If the red line is consistently above the grey cloud → Strong winner!
If the red line crosses through the grey lines → Marginal winner
If many grey lines are above red → Rerun optimizer, might be luck
```

---

### 2. 🏆 Best Results (No Graphs - Just Numbers!)

**What you see:**
- **Large metric cards** with your best strategy performance
  - Total Return %
  - Sharpe Ratio
  - Win Rate
  - Max Drawdown
  - Profit Factor
  - Total Trades
  
- **Optimal Parameters** in two columns:
  - KST Indicator settings (ROC, SMA, Signal)
  - Risk Management (Position size, Stop loss, ML threshold)

- **Export button** to save parameters to JSON

**Why this is useful:**
- Clean, professional results presentation
- Easy to screenshot and share
- All important numbers in one place
- Copy parameters to apply to live trading

**Example result:**
```
Total Return: +127.45%
Sharpe Ratio: 2.134
Win Rate: 68.3%
Max Drawdown: -12.4%

Parameters:
ROC 1: 8
ROC 2: 18
ML Threshold: 0.67
Position Size: 12.5%
```

---

### 3. ⚙️ Parameters Analysis

**What you see:**
- 9 scatter plots showing parameter vs performance
- Each point = one tested strategy
- Color gradient: Red (bad) → Yellow → Green (good)
- Red star ⭐ = your optimal parameter value

**Parameters visualized:**
1. ROC 1, 2, 3, 4 (momentum periods)
2. ML Threshold (trade probability cutoff)
3. Position Size
4. Stop Loss multiplier

**Why this is useful:**
- See which parameters matter most
- Find sweet spots (parameter ranges that work well)
- Identify dangerous zones (parameters that always lose)

**Example insights:**
```
ML Threshold scatter:
- Values 0.50-0.60: All losers (too aggressive)
- Values 0.65-0.75: All winners (optimal zone) ⭐
- Values 0.80-0.90: Mixed results (too conservative)

→ Stick to ML threshold 0.65-0.75!
```

---

### 4. 📊 Performance Distribution

**What you see:**
- 6 histograms showing distribution of results
- Red dashed line = your best strategy position
- Grey bars = frequency of results

**Metrics shown:**
1. **Return %** - Profit distribution
2. **Sharpe Ratio** - Risk-adjusted return
3. **Win Rate** - Percentage of winning trades
4. **Max Drawdown** - Worst loss period
5. **Profit Factor** - Gross profit / Gross loss
6. **Number of Trades** - Activity level

**Why this is useful:**
- See if your winner is an outlier or part of a cluster
- Understand the risk you took (how many strategies lost money)
- Validate that optimization didn't just get lucky

**Example interpretation:**
```
Return histogram:
- 20 strategies: -10% to 0%
- 50 strategies: 0% to +20%
- 25 strategies: +20% to +40%
- 5 strategies: +40% to +60%
- Your strategy: +127% ← OUTLIER! ⚠️

Red flag: If you're way above the pack, might be overfitting.
Validate on different time period before trading!
```

---

### 5. 🔍 Top 10 Analysis

**What you see:**
- Table with top 10 best strategies
- #1 highlighted in red
- Side-by-side comparison of all key metrics
- Summary statistics at bottom

**Why this is useful:**
- See how close the competition is
- Find alternative strategies if #1 seems risky
- Check if top strategies share common parameters

**Example table:**
```
Rank | Sharpe | Return | Win Rate | Trades | Max DD | ML Thresh
-----|--------|--------|----------|--------|--------|----------
#1   | 2.134  | 127.4% | 68.3%    | 234    | -12.4% | 0.67
#2   | 2.089  | 118.2% | 65.1%    | 198    | -14.2% | 0.71
#3   | 2.045  | 115.8% | 66.7%    | 221    | -11.9% | 0.69
...

→ Top 3 all use ML threshold 0.67-0.71 → Strong signal!
```

**Summary statistics:**
- Average return across ALL strategies
- Average Sharpe ratio
- How many were profitable
- Best performer rank

---

## 🎨 Design Features

### Black Background Theme
- Easy on the eyes for long analysis sessions
- Professional trader aesthetic
- High contrast for clear data visibility
- Red accent color for best strategy (stands out dramatically)

### Interactive Features
- **Zoom**: Click and drag on charts
- **Pan**: Shift+drag to move around
- **Hover**: Detailed tooltips on any data point
- **Reset**: Double-click to reset view
- **Download**: Camera icon to save charts as PNG

### Color Coding
- 🔴 **Red**: Best strategy, important metrics
- ⚪ **Grey transparent**: Other strategies (non-distracting)
- 🟢 **Green**: Positive metrics (profit, wins)
- 🔴 **Red/Orange**: Negative metrics (losses, drawdown)
- 🔵 **Blue**: Neutral metrics (trades, periods)
- 🟡 **Gold**: Special highlights

---

## 💡 Usage Tips

### 1. First Time Opening
**Do this:**
1. Start with "Equity Curves" tab → Get big picture
2. Go to "Best Results" → Check if metrics make sense
3. Check "Performance Distribution" → Validate not an outlier
4. Review "Top 10 Analysis" → See if winner is consistent

### 2. Validating Results
**Red flags to watch for:**
- ⚠️ Best strategy far above all others in equity curve
- ⚠️ Return is an extreme outlier in distribution
- ⚠️ Very few trades (<50) could be luck
- ⚠️ Max drawdown >30% could be dangerous

**Green flags (good signs):**
- ✅ Red line consistently above grey cloud
- ✅ Multiple good strategies in top 10 (not just one lucky winner)
- ✅ Reasonable number of trades (100-500)
- ✅ Max drawdown <20%

### 3. Choosing Parameters
**Best approach:**
1. Open "Parameters Analysis" tab
2. Find parameter sweet spots (dense green clusters)
3. Check if best strategy ⭐ is in a cluster (good!) or isolated (risky!)
4. Consider using average of top 10 instead of just #1

### 4. Exporting Results
**In "Best Results" tab:**
- Click "💾 Export Parameters to JSON"
- Creates `best_params.json` file
- Copy these to your live trading bot
- Or manually update `params.json`

---

## 🔧 Customization

### Change Port (if 8050 is busy)
Edit `dashboard.py` line 644:
```python
dashboard.run(port=9999, debug=False)  # Change 8050 → 9999
```

### Show More Strategies in Table
Edit `dashboard.py` line 556:
```python
top_10 = self.df_results.head(20)  # Change 10 → 20
```

### Change Color Theme
Edit colors in `dashboard.py`:
```python
# Line 80-85: Background colors
'backgroundColor': '#000000',  # Pure black
'backgroundColor': '#0a0a0a',  # Slightly lighter

# Line 215: Best strategy line color
line=dict(color='#FF0000', width=3),  # Red → '#00FF00' for green
```

---

## 🐛 Troubleshooting

### "Module 'dash' not found"
```bash
py -m pip install dash plotly
```

### "No results found"
```bash
# Run optimizer first
py ml_optimizer.py
```

### "Port 8050 already in use"
Change port in dashboard.py (see Customization above)

### Dashboard looks weird
- Try different browser (Chrome works best)
- Zoom browser to 100%
- Clear browser cache (Ctrl+F5)

### Charts not interactive
- Enable JavaScript in browser
- Disable ad blockers temporarily
- Update browser to latest version

---

## 📈 Next Steps After Viewing Dashboard

### 1. Validate Your Winner
```bash
# Test on different time period
# Edit create_sample_data.py to generate 2024-2025 data
py create_sample_data.py
py backtest_visual.py  # Use best params
```

### 2. Apply to Live Trading
```bash
# Export params from dashboard
# Or copy manually from "Best Results" page
# Update your trading bot configuration
```

### 3. Monitor Performance
```bash
# Re-run optimizer monthly
py ml_optimizer.py

# Compare new results to old
py dashboard.py
```

### 4. Refine Further
```bash
# If top 3 strategies are similar, try optimization focused on their range
# Edit ml_optimizer.py parameter ranges
# Run again for even better results
```

---

## 🎯 Key Takeaways

**Dashboard shows you:**
✅ Visual comparison of all tested strategies (equity curves)
✅ Detailed metrics of your best strategy (results page)
✅ Which parameters matter most (parameter analysis)
✅ Whether your winner is reliable (distribution analysis)
✅ Alternative strategies to consider (top 10 table)

**Red flags to watch:**
⚠️ Outlier performance (might be overfitting)
⚠️ Very few trades (might be luck)
⚠️ High max drawdown (dangerous)
⚠️ Isolated parameter values (not robust)

**What to do next:**
1. Validate on unseen data
2. Test with small position sizes first
3. Monitor live performance
4. Re-optimize regularly with new data

---

## 🎨 Enjoy Your Beautiful Dashboard!

The black background and red accent make analyzing results a pleasure. Take your time exploring each page and understanding what made your strategy successful.

**Happy Trading! 🚀**
