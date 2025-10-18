# KST Strategy - Quick Start Guide

**Simple KST (Know Sure Thing) trading strategy with beautiful interactive charts!**

---

## ✨ OPTIMIZED: 300 STRATEGIES + ML TIMING! ✨

**⚡ Recent improvements:**
- � Tests 300 strategies (100 per iteration)
- 🧠 ML controls timing (no forced cooldowns)
- 🎯 Smarter exits (ML learns when to close)
- � Beautiful black dashboard

**Quick launch:**
```powershell
py ml_optimizer.py    # Run optimizer (20-30 min, tests 300 strategies)
py dashboard.py       # Launch dashboard
```
Then open: **http://localhost:8050**

**Read:** `CHANGES.md` for what's new

---

## 📦 Installation (One Command)

```powershell
pip install backtesting pandas numpy bokeh
```

---

## 🚀 Quick Start (3 Steps)

### Step 1: Get Your Data

Put your CSV file in the `data/` folder with these columns:
```
time,open,high,low,close,volume
```

Name it: `BTCUSDT_backtest.csv` (or any symbol you want)

**Don't have data?** Generate sample data:
```powershell
python create_sample_data.py
```

### Step 2: Run Backtest

```powershell
python backtest_visual.py
```

That's it! An interactive chart will open in your browser! 🎉

### Step 3: Customize (Optional)

Edit `params.json` to change:
- Trading symbol
- Date range  
- KST parameters
- Position size
- Stop loss

---

## 📊 What You Get

- **Interactive Charts**: Zoom, pan, hover for details
- **Trade Markers**: See all entries/exits
- **KST Indicator**: Visual momentum signals
- **Full Statistics**: Win rate, Sharpe ratio, drawdown, etc.

---

## 🎯 Strategy Explained

**Buy Signal (Green)**: KST crosses above signal line → Go LONG  
**Sell Signal (Red)**: KST crosses below signal line → Go SHORT or Exit

**Risk Management**:
- Position size: 10% of equity
- Stop loss: 2× ATR (dynamic)
- Minimum hold: 10 bars (prevents overtrading)

---

## 🔧 Advanced Usage

### Different Symbol
```powershell
python backtest_visual.py --symbol ETHUSDT
```

### Date Range
```powershell
python backtest_visual.py --start 2023-01-01 --end 2024-12-31
```

### Optimize Parameters
```powershell
python backtest_visual.py --optimize
```
This finds the best KST settings automatically!

---

## 📁 Project Files

- `backtest_visual.py` - Main strategy file
- `params.json` - Configuration settings
- `create_sample_data.py` - Generate test data
- `data/` - Put your CSV files here
- `README.md` - Full documentation

---

## 💡 Tips

1. **Test with sample data first**: Run `create_sample_data.py` to see how it works
2. **Download real data**: Use Binance, TradingView, or any exchange
3. **Optimize carefully**: More trades doesn't always mean better results
4. **Commission matters**: Set realistic commission in `params.json`

---

## ❓ Troubleshooting

**"Import backtesting could not be resolved"**
```powershell
pip install backtesting bokeh
```

**"Data file not found"**
- Make sure CSV is in `data/` folder
- Check filename matches: `BTCUSDT_backtest.csv`
- Or run: `python create_sample_data.py`

**Chart doesn't open**
- Check your default browser
- Look for the URL in terminal output
- Try opening manually: `http://localhost:xxxxx`

---

## 🎓 Learn More

- **KST Indicator**: Momentum oscillator with 4 ROC timeframes
- **Backtesting.py**: https://kernc.github.io/backtesting.py/
- **Trading Strategy**: Crossover signals with risk management

---

**That's it! Keep it simple and trade smart! 📈**
