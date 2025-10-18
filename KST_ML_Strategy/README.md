# 🚀 SUPER SIMPLE ML STRATEGY

## Just 2 Commands!

---

## 1️⃣ Find Best Strategy

```powershell
py run_optimizer.py
```

**Takes 30 min. Tests 300 strategies. Opens dashboard automatically.**

---

## 2️⃣ Improve It

```powershell
py run_best.py
```

**Takes 10 min. Tests 100 variations around best. Makes it better.**

---

## 📊 That's All!

Dashboard opens at: **http://localhost:8050**

Shows your best strategy with all parameters.

---

## ⚠️ First Time?

If you see "data not found":
```powershell
py create_sample_data.py
```

Then run optimizer again.

---

## 🎯 Simple Workflow

```
Step 1: py run_optimizer.py (wait 30 min)
Step 2: Check dashboard for best strategy
Step 3: py run_best.py (wait 10 min)  
Step 4: Even better strategy!
Step 5: Repeat step 3 to keep improving
```

---

## 📁 Important Files

- `run_optimizer.py` - Run first (finds best)
- `run_best.py` - Run to improve
- `final_best.csv` - Your winner saved here
- `RUN.md` - More details if needed

**Ignore everything else!**

---

## 💡 Old Way (Manual)

**Done!** Interactive chart opens in your browser! 🎉

---

## 📊 What is KST?

**Know Sure Thing** is a momentum indicator that combines 4 different ROC (Rate of Change) timeframes:
- ROC 10, smoothed with SMA 10
- ROC 15, smoothed with SMA 10  
- ROC 20, smoothed with SMA 10
- ROC 30, smoothed with SMA 15

These are weighted (1, 2, 3, 4) and summed to create the KST line. A 9-period SMA of KST creates the signal line.

**Trading Signals:**
- 📈 **BUY**: When KST crosses ABOVE signal line (green)
- 📉 **SELL**: When KST crosses BELOW signal line (red)

---

## 🎯 Strategy Features

✅ **Pure KST Crossover** - No complicated filters  
✅ **Risk Management** - ATR-based stop loss  
✅ **Interactive Charts** - Zoom, pan, hover for details  
✅ **Easy Configuration** - Edit `params.json`  
✅ **Fast Backtesting** - Results in seconds  
✅ **Parameter Optimization** - Find best settings automatically

---

## 📁 Files

- `backtest_visual.py` - Main strategy (run this!)
- `create_sample_data.py` - Generate test data
- `params.json` - All settings in one place
- `START.md` - Step-by-step guide
- `data/` - Put your CSV files here

---

## 🔧 Configuration

Edit `params.json` to customize:

```json
{
  "symbol": "BTCUSDT",
  "start_date": "2020-01-01",
  "end_date": "2024-12-31",
  
  "kst_parameters": {
    "roc_periods": [10, 15, 20, 30],
    "sma_periods": [10, 10, 10, 15],
    "signal_period": 9
  },
  
  "risk_management": {
    "position_size": 0.10,
    "stop_loss_atr_multiplier": 2.0,
    "min_holding_bars": 10
  }
}
```

---

## 💡 Usage Examples

### Basic Backtest
```powershell
python backtest_visual.py
```

### Different Symbol
```powershell
python backtest_visual.py --symbol ETHUSDT
```

### Custom Date Range
```powershell
python backtest_visual.py --start 2023-01-01 --end 2024-12-31
```

### Optimize Parameters
```powershell
python backtest_visual.py --optimize
```
Finds best KST settings automatically!

---

## 📈 Results

The backtest shows:
- **Equity Curve**: Your account balance over time
- **Trade Markers**: Entry/exit points on chart
- **KST Indicator**: Visual momentum signals
- **Statistics**: Win rate, Sharpe ratio, max drawdown, etc.

**Key Metrics:**
- Return %
- Sharpe Ratio (risk-adjusted return)
- Max Drawdown (biggest loss)
- Win Rate %
- Number of Trades

---

## 🎓 Understanding the Strategy

### Entry Rules
1. Wait for KST to cross above signal line → **GO LONG**
2. Wait for KST to cross below signal line → **GO SHORT**

### Exit Rules
- Opposite crossover signal
- Stop loss hit (2× ATR)
- Can also use time-based exits

### Risk Management
- **Position Size**: 10% of equity per trade
- **Stop Loss**: 2× ATR (adapts to volatility)
- **Min Holding**: 10 bars (prevents overtrading)

---

## 🛠️ Troubleshooting

**Import Error?**
```powershell
pip install backtesting bokeh pandas numpy
```

**Data Not Found?**
- Check file is in `data/` folder
- Filename: `BTCUSDT_backtest.csv`
- Or run: `python create_sample_data.py`

**Chart Doesn't Open?**
- Look for URL in terminal
- Check your default browser
- Manually open: `http://localhost:xxxxx`

---

## 📚 Learn More

- **KST Indicator**: https://school.stockcharts.com/doku.php?id=technical_indicators:know_sure_thing_kst
- **Backtesting.py**: https://kernc.github.io/backtesting.py/
- **Rate of Change (ROC)**: https://www.investopedia.com/terms/p/pricerateofchange.asp

---

## ✨ Tips for Success

1. **Start Simple**: Test with sample data first
2. **Realistic Commissions**: Set proper commission rates
3. **Don't Overoptimize**: Best backtest ≠ best real trading
4. **Understand Drawdowns**: Know your risk tolerance
5. **Test Multiple Timeframes**: What works on 1h might fail on 1d

---

## 📝 License

Free to use and modify for personal trading!

---

**Happy Trading! 🚀**

Need help? Check `START.md` for detailed instructions.
