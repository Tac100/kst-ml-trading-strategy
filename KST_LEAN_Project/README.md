# 🚀 KST Strategy - QuantConnect LEAN Project# KST Strategy - QuantConnect LEAN Project# KST NQ Optimizer# KST NQ Optimizer



Optimize Know Sure Thing (KST) momentum strategy on NQ futures using QuantConnect LEAN with Optuna.



---## 📦 What's Included



## ✨ **NEW: Real-Time Optuna Dashboard!**



- 📊 **Live charts** showing optimization progress**Essential Files Only:**Optimize Know Sure Thing (KST) strategy on NQ futures using QuantConnect LEAN.## 🚀 Quick Start

- ⏸️ **Pause anytime** (Ctrl+C) - auto-saves to database

- 🔄 **Resume later** - even after days, PC restart, etc.- `main.py` - KST trading algorithm

- 📈 **Beautiful visualizations**: parameter importance, optimization history, contour plots

- 💾 **Never lose progress** - every trial saved immediately- `optimize.py` - Smart optimizer (Optuna)



---- `grid_search.py` - Exhaustive grid search



## 📦 What's Included- `test_kst.py` - Unit tests---**Double-click this file:** `START_HERE.ps1`



### **Core Files:**- `RUN.bat` - Main launcher

- `main.py` - KST trading algorithm (11.9 KB)

- `optimize.py` - Optuna smart optimizer with dashboard support- `config.json` - Project configuration

- `grid_search.py` - Exhaustive parameter search

- `test_kst.py` - Unit tests- `lean.json` - LEAN engine configuration



### **Configuration:**- `requirements.txt` - Python dependencies## 🚀 Quick StartThat's it! Everything is automated.

- `config.json` - Project settings

- `lean.json` - LEAN engine configuration  

- `requirements.txt` - Python dependencies (includes optuna-dashboard)

## 🚀 Setup on New PC

### **Launchers:**

- `RUN.bat` - **MAIN MENU** (5 options including pause/resume)

- `view_dashboard.bat` - Launch dashboard separately

### 1. Install Prerequisites### **Double-click: `RUN.bat`**---

### **Documentation:**

- `README.md` - This file- **Docker Desktop**: https://www.docker.com/products/docker-desktop

- `DASHBOARD_GUIDE.md` - **Complete dashboard usage guide** ⭐

- **Python 3.8+**: https://www.python.org/downloads/

---

- **LEAN CLI**: `pip install lean`

## 🎮 Quick Start (5 Simple Steps)

Choose an option:## 📁 What's in this folder

### 1️⃣ **Install Prerequisites**

### 2. Login to QuantConnect

- **Docker Desktop**: https://www.docker.com/products/docker-desktop

- **Python 3.8+**: https://www.python.org/downloads/```bash- **1** - Quick test (2 minutes)

- **LEAN CLI**: Run `pip install lean` in terminal

lean login

### 2️⃣ **Login to QuantConnect**

```- **2** - Smart optimization (2-4 hours)```

```bash

lean loginEnter your QuantConnect credentials (must have verified email).

```

- **3** - Exhaustive search (1-2 days)KST_NQ_Optimizer/

> **Important:** Your email must be verified! Check your inbox for verification link.

### 3. Initialize LEAN

### 3️⃣ **Initialize LEAN**

```bash│

```bash

lean initlean init

```

```---├── START_HERE.ps1          ⭐ START HERE - Double-click this!

This downloads market data configuration (~210 MB).



### 4️⃣ **Install Python Dependencies**

### 4. Install Python Dependencies├── GUIDE.md                📖 Complete documentation

```bash

pip install -r requirements.txt```bash

```

pip install -r requirements.txt## 📋 What You Need├── check_status.ps1        📊 Monitor progress

This installs Optuna, dashboard, pandas, etc.

```

### 5️⃣ **Run Optimization!**

│

```bash

Double-click: RUN.bat### 5. Run the Strategy

```

```bash✅ Docker Desktop (must be running)  ├── main.py                 🔧 Strategy implementation

Choose your option:

- **Option 1**: Quick test (2 min) - Verify setup worksRUN.bat

- **Option 2**: Smart optimization (2-4h) - **RECOMMENDED** ⭐

- **Option 3**: Resume optimization - Continue after pause```✅ Python 3.8+  ├── optimize.py             🧠 Smart optimizer

- **Option 4**: View dashboard - Charts only

- **Option 5**: Exhaustive search (1-2 days) - All combinations



---Choose:✅ QuantConnect account (free)├── grid_search.py          🔍 Exhaustive optimizer



## 📊 Using the Dashboard- **Option 1**: Quick test (2 min)



### **Start Dashboard While Optimizing (Recommended):**- **Option 2**: Smart optimization (2-4 hours)├── test_kst.py            🧪 Unit tests



1. **First window**: Double-click `RUN.bat` → Choose **Option 2**- **Option 3**: Exhaustive search (8+ hours)

2. **Second window**: Double-click `view_dashboard.bat`

3. **Browser opens**: `http://localhost:8080` with real-time charts---│



### **What You'll See:**## 📋 Notes



- 📈 **Optimization History** - Sharpe ratio improving over trials├── config.json             ⚙️ QuantConnect config

- 🎯 **Parameter Importance** - Which parameters matter most

- 🌈 **Parallel Coordinates** - Parameter relationships  - **Email Verification**: Your QuantConnect account email must be verified

- 🗺️ **Contour Plots** - 2D parameter interactions

- 📊 **Hyperparameter Distributions** - Best value ranges- **Docker Required**: Must be running before executing backtests## 📁 Essential Files├── requirements.txt        📦 Dependencies



---- **Data**: LEAN will download market data automatically (210 MB)



## ⏸️ Pause & Resume Workflow├── .gitignore             🔒 Git rules



### **To Pause Optimization:**## 🎯 Strategy Details



```- **`RUN.bat`** ← Start here│

Press Ctrl+C in the RUN.bat window

```**Asset**: NQ Futures  



- ✅ Current trial finishes completely**Timeframe**: 1-minute bars  - **`main.py`** - KST strategy└── results/                📁 Results appear here

- ✅ Progress saved to `optuna_study.db`

- ✅ **Safe to close window and turn off PC****Period**: 2020-present  



### **To Resume Later:****Indicator**: KST (Know Sure Thing) momentum  - **`optimize.py`** - Smart optimization```



```**Optimization**: Walk-forward validation (24-month train, 6-month test)

Double-click RUN.bat → Option 3 (Resume)

Enter target: 100 (if you want 50 more trials)- **`grid_search.py`** - Exhaustive search

```

---

- ✅ Loads `optuna_study.db` from disk

- ✅ Continues from exact trial number- **`GUIDE.md`** - Full documentation---

- ✅ All previous trials still in database

**Ready to optimize!** 🚀

**You can pause/resume unlimited times!**

- **`results/`** - Results appear here

---

## 💡 What you can do

## 🎯 Strategy Details

---

| Parameter | Value |

|-----------|-------|| Option | Time | Description |

| **Asset** | NQ Futures (Nasdaq-100 E-mini) |

| **Timeframe** | 1-minute bars |## 💡 Tips|--------|------|-------------|

| **Period** | 2020 - Present |

| **Indicator** | KST (Know Sure Thing) momentum || **Quick Test** | 2 min | Test once with defaults |

| **Optimization** | Walk-forward validation |

| **Train Window** | 24 months |1. **First run:** Choose Option 1 to test| **Smart Search** | 2-4 hours | AI finds best settings |

| **Test Window** | 6 months |

| **Roll Forward** | 6 months |2. **Find best settings:** Choose Option 2| **Complete Search** | 1-2 days | Tests ALL combinations (nonstop) |



---3. **Results:** Check `results/` folder



## 📁 Files Created During Optimization---



After running, you'll have:---



1. **`optuna_study.db`** - SQLite database (all trials, persistent)## 📖 Need help?

2. **`optuna_results.csv`** - Sorted results table

3. **`results/`** folder - Individual LEAN backtest outputs## 🐳 Troubleshooting



**To transfer to new PC:** Copy entire folder including `optuna_study.db`!Open `GUIDE.md` for complete documentation.



---**"Docker not running"** → Start Docker Desktop  



## 🆘 Troubleshooting**"Python not found"** → RUN.bat finds it automatically  ---



### **Error: "Docker is not running"****"LEAN error"** → Run `lean login` first

```

Solution: Start Docker Desktop, wait for it to fully load**Ready?** Double-click `START_HERE.ps1` to begin! 🎉

```

**More help:** Read `GUIDE.md`

### **Error: "authentication required - email must be verified"**

```---

Solution: 

1. Check your email for QuantConnect verification link---

2. Click the link to verify

3. Run: lean logout##  IMPORTANT UPDATE:

4. Run: lean login

5. Try againThat's it! Simple. 🚀

```

###  LEAN Successfully Initialized!

### **Error: "optuna_dashboard not found"**

```You downloaded LEAN and set up the project (210 MB of data).

Solution: pip install -r requirements.txt

```###  Next Step: Install Docker



### **Dashboard shows 0 trials**LEAN requires Docker to run backtests. Without Docker, you'll get:

``````

Solution: Error: Please make sure Docker is installed and running

1. Make sure optimization is running (Option 2)```

2. Wait for first trial to complete (~2-5 min)

3. Refresh browser**Quick Fix:**

```1. **Double-click `INSTALL_DOCKER.bat`** for guided installation

2. Or download: https://www.docker.com/products/docker-desktop/

---3. After installing, **restart your computer**

4. Start Docker Desktop

## 📚 Documentation5. Run `CHECK_SETUP.bat` to verify

6. Then run `START.bat`!

- **Dashboard Guide**: Read `DASHBOARD_GUIDE.md` for complete dashboard instructions

- **QuantConnect Docs**: https://www.lean.io/docs/---

- **Optuna Docs**: https://optuna.readthedocs.io/

##  Check Your Setup:

---

Run **`CHECK_SETUP.bat`** to see what's ready:

## 💡 Pro Tips- [OK] Python

- [OK] LEAN CLI  

1. **Two windows**: Run optimization (Option 2) + dashboard (Option 4) simultaneously- [OK] LEAN Credentials

2. **Pause often**: Ctrl+C every 20 trials to save progress safely- [X] Docker  **Install this next!**

3. **Backup database**: Copy `optuna_study.db` for safety- [OK] Project Files

4. **Start small**: Begin with 50 trials, resume to 100, then 200+

5. **Monitor dashboard**: If Sharpe not improving after 30 trials, consider adjusting parameter ranges---



---##  Helpful Files:



## 📞 Quick Reference- **`INSTALL_DOCKER.bat`** - Docker installation guide

- **`CHECK_SETUP.bat`** - Verify all requirements

| Task | Action |- **`DOCKER_SETUP.md`** - Detailed Docker info

|------|--------|- **`QUICK_FIX.md`** - Troubleshooting guide

| Start optimization | `RUN.bat` → Option 2 |

| View real-time charts | `view_dashboard.bat` |---

| Pause | Press `Ctrl+C` |

| Resume | `RUN.bat` → Option 3 | **You're 90% there! Just install Docker and you're ready to go!**

| View results | Open `optuna_results.csv` |
| Check best parameters | Dashboard → "Best Trial" tab |

---

## 🎓 What is Optuna?

Optuna is a hyperparameter optimization framework that uses:

- **TPE Algorithm** (Tree-structured Parzen Estimator)
- **Bayesian Optimization** - Learns from each trial
- **Smart Sampling** - Focuses on promising parameter regions
- **Much faster** than grid search (50-200 trials vs. thousands)

Used by: Toyota, Microsoft, Preferred Networks, and many others.

---

**Happy optimizing!** 🚀  
**Your progress is always safe with auto-save!** ✅
