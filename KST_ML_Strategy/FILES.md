# 📁 FILE ORGANIZATION - WHAT TO USE

## ✅ USE THESE (Only 4 files!)

### 1. Start Here:
```
QUICKSTART.md         ← Read this (30 seconds)
README.md             ← Or read this (2 minutes)
```

### 2. Run These:
```
run_optimizer.py      ← Find best strategy
run_best.py           ← Improve best strategy
```

### 3. Results:
```
final_best.csv        ← Your winner saved here
dashboard.py          ← Opens automatically
```

---

## ❌ IGNORE THESE (Don't Worry About Them)

### Background Processing:
```
ml_optimizer.py       ← Called by run_optimizer.py
backtest_visual.py    ← Old manual way
create_sample_data.py ← Auto-run if needed
params.json           ← Not used anymore
```

### Documentation (Optional Reading):
```
RUN.md                ← Explains the 2 commands
CHANGES.md            ← What changed recently
BEFORE_AFTER.md       ← Comparison details
DASHBOARD_GUIDE.md    ← Dashboard features
DASHBOARD_PREVIEW.md  ← How it looks
DASHBOARD_README.md   ← Dashboard quick start
COMPLETE_WORKFLOW.md  ← Detailed workflow
HOW_TO_USE.md         ← Old instructions
ML_OPTIMIZER_GUIDE.md ← ML concepts
PROJECT_OVERVIEW.md   ← Big picture
QUICK_START_ML.md     ← Old ML guide
START.md              ← Old start guide
SUMMARY.md            ← System overview
```

### Generated Results:
```
iteration_1_results.csv
iteration_2_results.csv
iteration_3_results.csv
final_ml_optimization_results.csv
improved_results_*.csv
```

---

## 🎯 SUPER SIMPLE WORKFLOW

### What You Need:
1. Read: `QUICKSTART.md` (30 sec)
2. Run: `py run_optimizer.py` (30 min)
3. Run: `py run_best.py` (10 min, repeat as needed)
4. Check: `final_best.csv` (your winner!)

### What You DON'T Need:
- Everything else is automatic
- Documentation is optional
- You can ignore 90% of the files

---

## 📊 File Purpose Quick Reference

| File | Purpose | Do You Need It? |
|------|---------|----------------|
| **QUICKSTART.md** | 30-second instructions | ✅ READ THIS |
| **README.md** | Full instructions | ✅ OR READ THIS |
| **run_optimizer.py** | Find best strategy | ✅ RUN THIS FIRST |
| **run_best.py** | Improve strategy | ✅ RUN TO IMPROVE |
| **final_best.csv** | Your winner | ✅ CHECK THIS |
| **dashboard.py** | View results | ✅ AUTO-OPENS |
| RUN.md | Command details | 📖 Optional |
| ml_optimizer.py | Background worker | ⚙️ Auto-used |
| backtest_visual.py | Old manual way | 🗑️ Ignore |
| Other .md files | Documentation | 📖 Optional reading |
| *_results.csv | All test results | 📊 For analysis |

---

## 💡 When To Read Documentation

### Never:
If you just want to run the optimizer and get results.

### Maybe:
- `RUN.md` - If you want to understand what the 2 commands do
- `DASHBOARD_GUIDE.md` - If you want to understand dashboard features

### Probably Not:
- Everything else (advanced topics, technical details, old guides)

---

## 🎯 Keep It Simple

**Only remember these 2 commands:**

```powershell
# Command 1: Find best
py run_optimizer.py

# Command 2: Improve it
py run_best.py
```

**Everything else is automatic!** 🚀

---

## 🗂️ Folder Structure (Visual)

```
KST_ML_Strategy/
│
├── 📄 QUICKSTART.md        ← START HERE (30 sec)
├── 📄 README.md            ← Or start here (2 min)
│
├── ⚡ run_optimizer.py     ← RUN THIS FIRST
├── ⚡ run_best.py          ← RUN TO IMPROVE
│
├── 📊 dashboard.py         ← Auto-opens
├── 📁 final_best.csv       ← Your winner
│
├── ⚙️  ml_optimizer.py     ← Background (ignore)
├── ⚙️  backtest_visual.py  ← Old way (ignore)
├── ⚙️  create_sample_data.py ← Auto-run (ignore)
│
├── 📖 RUN.md               ← Optional docs
├── 📖 CHANGES.md           ← Optional docs
├── 📖 (10+ more .md files) ← Optional docs
│
├── 📁 data/                ← Created automatically
└── 📊 *_results.csv        ← Generated files
```

---

## 🚀 TL;DR

**Read:** `QUICKSTART.md`  
**Run:** `py run_optimizer.py`  
**Improve:** `py run_best.py`  
**Results:** `final_best.csv`  

**Ignore:** Everything else! 

It's that simple! 🎉
