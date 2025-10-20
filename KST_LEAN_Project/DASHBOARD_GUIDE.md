# 🚀 OPTUNA DASHBOARD - Quick Start Guide

## ✨ What You Now Have

Your optimizer now includes:

✅ **Real-time Dashboard** - Beautiful charts updating as optimization runs  
✅ **Pause/Resume** - Stop anytime (Ctrl+C), resume later with all progress saved  
✅ **Auto-Save** - Every trial saved to SQLite database immediately  
✅ **Turn Off PC Safely** - Come back days later and continue exactly where you left off

---

## 📊 How to Use Dashboard

### **Method 1: Start Dashboard While Optimizing (RECOMMENDED)**

1. **Double-click `RUN.bat`** → Choose **Option 2** (Smart Optimization)
2. **Open a second window** → Double-click `view_dashboard.bat`
3. **Watch real-time charts** in your browser at `http://localhost:8080`

### **Method 2: View Dashboard After Optimization**

1. Run optimization first (Option 2 in `RUN.bat`)
2. Later, view results: Double-click `view_dashboard.bat`

---

## ⏸️ Pause & Resume Workflow

### **To Pause:**
```
Press Ctrl+C in the optimization window
```
- ✅ Current trial finishes completely
- ✅ All progress saved to `optuna_study.db`
- ✅ Safe to close window and turn off PC

### **To Resume:**
```
Double-click RUN.bat → Choose Option 3 (Resume)
Enter target: 100 (if you want 50 more trials)
```
- ✅ Loads previous progress from database
- ✅ Continues from exact trial number where you stopped
- ✅ All previous trials still available

---

## 📈 What Dashboard Shows

### **Real-Time Charts:**

1. **Optimization History** 📊
   - Each trial's Sharpe ratio over time
   - Best value so far (blue line)
   - See if optimization is improving

2. **Parameter Importances** 🎯
   - Which parameters affect performance most
   - Focus on tuning important ones

3. **Parallel Coordinates** 🌈
   - How parameter combinations perform
   - Visual patterns in good/bad trials

4. **Contour Plots** 🗺️
   - 2D relationships between parameters
   - Find optimal parameter regions

5. **Hyperparameter Distributions** 📉
   - What values work best for each parameter
   - See where Optuna is searching

---

## 💾 Database File

**File:** `optuna_study.db`

- SQLite database storing all trials
- Automatically created on first run
- Safe to copy for backup
- Can share with others to review results

**Size:** ~1-5 MB for 100 trials

---

## 🎮 RUN.bat Menu Explained

```
Option 1: Quick Test
  - Runs unit tests (no optimization)
  - Takes 2 minutes
  - No dashboard needed

Option 2: Smart Optimization ⭐ BEST FOR FIRST RUN
  - Runs 50 trials with Optuna
  - Auto-saves progress
  - Can pause with Ctrl+C
  - Takes 2-4 hours
  - USE THIS to start optimization

Option 3: Resume Optimization ⭐ USE AFTER PAUSING
  - Continues from last pause point
  - Loads optuna_study.db
  - Specify TOTAL trials (e.g., 100 if you had 50)

Option 4: View Dashboard ⭐ CHARTS ONLY
  - Opens dashboard at http://localhost:8080
  - View results without running new trials
  - Great for reviewing finished optimizations

Option 5: Exhaustive Search
  - Grid search (not Optuna)
  - Takes 1-2 days
  - No dashboard support
```

---

## 🔄 Typical Workflow

### **Day 1 (2-4 hours of PC time):**
```
1. Double-click RUN.bat → Option 2 (50 trials)
2. Double-click view_dashboard.bat (in second window)
3. Watch charts update in real-time
4. After 2 hours, press Ctrl+C to pause
5. Turn off PC
```

### **Day 2 (2-4 more hours):**
```
1. Double-click RUN.bat → Option 3 (Resume)
2. Enter 100 (for 50 more trials, total 100)
3. Double-click view_dashboard.bat to watch
4. Let it finish or pause again
```

### **Day 3 (Review results):**
```
1. Double-click RUN.bat → Option 4 (View Dashboard)
2. Review all 100 trials in charts
3. Check optuna_results.csv for best parameters
4. Use best parameters in your strategy!
```

---

## 📁 Files Created

After optimization you'll have:

1. **`optuna_study.db`** - SQLite database with all trials (persistent)
2. **`optuna_results.csv`** - Sorted results table (human-readable)
3. **`results/`** - Individual backtest outputs from LEAN

**Transfer all 3 to new PC to continue optimization there!**

---

## 🆘 Troubleshooting

### **Dashboard won't open:**
```
Error: optuna_study.db not found
Solution: Run Option 2 first to start optimization
```

### **Resume says no optimization found:**
```
Error: No optuna_study.db
Solution: Run Option 2 first, then use Option 3 to resume
```

### **Dashboard shows 0 trials:**
```
Problem: Database is new, no trials yet
Solution: Wait for first trial to complete (2-5 minutes)
         Refresh browser
```

### **Python error: optuna_dashboard not installed:**
```
Solution: pip install -r requirements.txt
```

---

## 🎯 Pro Tips

1. **Two windows:** Run optimization + dashboard simultaneously
2. **Pause often:** Ctrl+C after every 10-20 trials to save progress
3. **Backup database:** Copy `optuna_study.db` to safe location
4. **Increase trials gradually:** Start with 50, resume to 100, then 200
5. **Check dashboard:** If Sharpe not improving after 30 trials, stop and adjust ranges

---

## 📞 Quick Reference

| Action | Command |
|--------|---------|
| Start new optimization | `RUN.bat` → Option 2 |
| Pause | Press `Ctrl+C` |
| Resume | `RUN.bat` → Option 3 |
| View charts | `RUN.bat` → Option 4 |
| View results | Open `optuna_results.csv` |

---

**Happy optimizing!** 🚀 Your progress is always safe! ✅
