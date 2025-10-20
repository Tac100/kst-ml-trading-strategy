# region imports
from AlgorithmImports import *
import json
import os
from datetime import datetime, timedelta
# endregion

class KSTNQOptimizer(QCAlgorithm):
    """
    Know Sure Thing (KST) strategy on NQ futures at 1-minute resolution.
    Optimizes for maximum Sharpe ratio with walk-forward testing.
    """
    
    def Initialize(self):
        """Initialize algorithm parameters and data subscriptions."""
        
        # Get date range from environment or use defaults
        start_date_str = os.getenv('START_DATE', '2020-01-01')
        end_date_str = os.getenv('END_DATE', '2025-10-19')
        
        self.SetStartDate(datetime.strptime(start_date_str, '%Y-%m-%d'))
        self.SetEndDate(datetime.strptime(end_date_str, '%Y-%m-%d'))
        self.SetCash(100000)
        
        # Get parameters from environment or use defaults
        self.roc1 = int(os.getenv('ROC1', '10'))
        self.roc2 = int(os.getenv('ROC2', '15'))
        self.roc3 = int(os.getenv('ROC3', '20'))
        self.roc4 = int(os.getenv('ROC4', '30'))
        
        self.sma1 = int(os.getenv('SMA1', '10'))
        self.sma2 = int(os.getenv('SMA2', '10'))
        self.sma3 = int(os.getenv('SMA3', '10'))
        self.sma4 = int(os.getenv('SMA4', '15'))
        
        self.signal_len = int(os.getenv('SIGNAL_LEN', '9'))
        self.cooldown_period = int(os.getenv('COOLDOWN', '10'))
        
        # Validate parameters
        if not self._validate_parameters():
            self.Error("Invalid parameters: ROC lengths must be strictly increasing")
            self.Quit()
            return
        
        # Add NQ futures with continuous contract
        self.futures_symbol = self.AddFuture(
            Futures.Indices.NASDAQ100EMini,
            Resolution.Minute,
            fillForward=True,
            extendedMarketHours=False
        )
        
        # Set brokerage model for realistic commissions
        self.SetBrokerageModel(BrokerageName.InteractiveBrokersBrokerage, AccountType.Margin)
        
        # Calculate warm-up period
        self.warmup_bars = self.roc4 + self.sma4 + self.signal_len + 100
        self.SetWarmUp(self.warmup_bars, Resolution.Minute)
        
        # Initialize indicators
        self.kst_values = RollingWindow[float](2)
        self.signal_values = RollingWindow[float](2)
        
        # ROC indicators
        self.roc_indicator1 = self.ROC(self.futures_symbol.Value, self.roc1, Resolution.Minute)
        self.roc_indicator2 = self.ROC(self.futures_symbol.Value, self.roc2, Resolution.Minute)
        self.roc_indicator3 = self.ROC(self.futures_symbol.Value, self.roc3, Resolution.Minute)
        self.roc_indicator4 = self.ROC(self.futures_symbol.Value, self.roc4, Resolution.Minute)
        
        # SMA of ROCs
        self.sma_roc1 = IndicatorExtensions.SMA(self.roc_indicator1, self.sma1)
        self.sma_roc2 = IndicatorExtensions.SMA(self.roc_indicator2, self.sma2)
        self.sma_roc3 = IndicatorExtensions.SMA(self.roc_indicator3, self.sma3)
        self.sma_roc4 = IndicatorExtensions.SMA(self.roc_indicator4, self.sma4)
        
        # State tracking
        self.cooldown_until = None
        self.current_contract = None
        self.previous_kst = None
        self.previous_signal = None
        
        # Performance tracking
        self.trades = []
        self.entry_price = None
        self.entry_time = None
        
        self.Debug(f"Initialized with ROC:[{self.roc1},{self.roc2},{self.roc3},{self.roc4}] "
                  f"SMA:[{self.sma1},{self.sma2},{self.sma3},{self.sma4}] "
                  f"Signal:{self.signal_len} Cooldown:{self.cooldown_period}")
    
    def _validate_parameters(self):
        """Validate that parameters meet requirements."""
        # ROC lengths must be strictly increasing
        if not (self.roc1 < self.roc2 < self.roc3 < self.roc4):
            return False
        
        # SMA and signal lengths must be >= 2
        if any(x < 2 for x in [self.sma1, self.sma2, self.sma3, self.sma4, self.signal_len]):
            return False
        
        # Check ranges
        if not (5 <= self.roc1 <= 20):
            return False
        if not (self.roc1 + 1 <= self.roc2 <= 30):
            return False
        if not (self.roc2 + 1 <= self.roc3 <= 45):
            return False
        if not (self.roc3 + 1 <= self.roc4 <= 90):
            return False
        if not all(5 <= x <= 60 for x in [self.sma1, self.sma2, self.sma3, self.sma4]):
            return False
        if not (5 <= self.signal_len <= 30):
            return False
        if not (0 <= self.cooldown_period <= 200):
            return False
        
        return True
    
    def OnData(self, data: Slice):
        """Called every time step with new data."""
        
        if self.IsWarmingUp:
            return
        
        # Get current contract (front month)
        if not self.current_contract or not data.ContainsKey(self.current_contract):
            self.current_contract = self._get_front_contract(data)
            if self.current_contract is None:
                return
        
        # Check if all indicators are ready
        if not self._indicators_ready():
            return
        
        # Calculate KST
        try:
            kst = self._calculate_kst()
            if kst is None:
                return
            
            # Calculate signal line (SMA of KST)
            self.kst_values.Add(kst)
            if self.kst_values.Count < self.signal_len:
                return
            
            signal = sum([self.kst_values[i] for i in range(min(self.signal_len, self.kst_values.Count))]) / self.signal_len
            self.signal_values.Add(signal)
            
            if self.signal_values.Count < 2:
                return
            
        except Exception as e:
            self.Error(f"Error calculating KST: {str(e)}")
            return
        
        # Get current and previous values for crossover detection
        current_kst = self.kst_values[0]
        previous_kst = self.kst_values[1]
        current_signal = self.signal_values[0]
        previous_signal = self.signal_values[1]
        
        # Check if we're in cooldown
        in_cooldown = self.cooldown_until and self.Time < self.cooldown_until
        
        # Entry logic: KST crosses above Signal (and not in cooldown)
        if not self.Portfolio.Invested and not in_cooldown:
            if previous_kst <= previous_signal and current_kst > current_signal:
                self._enter_long(data)
        
        # Exit logic: KST crosses below Signal
        elif self.Portfolio.Invested:
            if previous_kst >= previous_signal and current_kst < current_signal:
                self._exit_position(data)
    
    def _indicators_ready(self):
        """Check if all indicators are ready."""
        return (self.sma_roc1.IsReady and self.sma_roc2.IsReady and 
                self.sma_roc3.IsReady and self.sma_roc4.IsReady)
    
    def _calculate_kst(self):
        """Calculate the KST indicator value."""
        try:
            kst = (1 * self.sma_roc1.Current.Value +
                   2 * self.sma_roc2.Current.Value +
                   3 * self.sma_roc3.Current.Value +
                   4 * self.sma_roc4.Current.Value)
            return kst
        except:
            return None
    
    def _get_front_contract(self, data: Slice):
        """Get the front month futures contract."""
        for chain in data.FutureChains:
            contracts = [x for x in chain.Value if x.Expiry > self.Time]
            if not contracts:
                continue
            
            # Sort by expiry and get front month
            contracts = sorted(contracts, key=lambda x: x.Expiry)
            return contracts[0].Symbol
        
        return None
    
    def _enter_long(self, data: Slice):
        """Enter a long position with 100% capital."""
        if self.current_contract and data.ContainsKey(self.current_contract):
            self.SetHoldings(self.current_contract, 1.0)
            self.entry_price = data[self.current_contract].Close
            self.entry_time = self.Time
            self.Debug(f"LONG at {self.entry_price} on {self.Time}")
    
    def _exit_position(self, data: Slice):
        """Exit position and start cooldown."""
        if self.current_contract and data.ContainsKey(self.current_contract):
            exit_price = data[self.current_contract].Close
            
            # Record trade
            if self.entry_price:
                pnl = (exit_price - self.entry_price) / self.entry_price
                self.trades.append({
                    'entry_time': self.entry_time,
                    'exit_time': self.Time,
                    'entry_price': self.entry_price,
                    'exit_price': exit_price,
                    'pnl': pnl,
                    'bars_held': int((self.Time - self.entry_time).total_seconds() / 60)
                })
            
            self.Liquidate(self.current_contract)
            
            # Start cooldown
            if self.cooldown_period > 0:
                self.cooldown_until = self.Time + timedelta(minutes=self.cooldown_period)
            
            self.Debug(f"EXIT at {exit_price} on {self.Time}, PnL: {pnl:.2%}")
            
            self.entry_price = None
            self.entry_time = None
    
    def OnEndOfAlgorithm(self):
        """Save results to JSON file."""
        
        # Calculate performance metrics
        total_trades = len(self.trades)
        winning_trades = len([t for t in self.trades if t['pnl'] > 0])
        win_rate = winning_trades / total_trades if total_trades > 0 else 0
        
        # Get portfolio statistics
        sharpe = self.Portfolio.Statistics.SharpeRatio if hasattr(self.Portfolio, 'Statistics') else 0
        total_return = (self.Portfolio.TotalPortfolioValue - 100000) / 100000
        
        # Calculate max drawdown
        max_dd = 0
        peak = 100000
        for trade in self.trades:
            value = 100000 * (1 + sum(t['pnl'] for t in self.trades if t['exit_time'] <= trade['exit_time']))
            if value > peak:
                peak = value
            dd = (peak - value) / peak
            if dd > max_dd:
                max_dd = dd
        
        results = {
            'Parameters': {
                'ROC1': self.roc1,
                'ROC2': self.roc2,
                'ROC3': self.roc3,
                'ROC4': self.roc4,
                'SMA1': self.sma1,
                'SMA2': self.sma2,
                'SMA3': self.sma3,
                'SMA4': self.sma4,
                'SignalLength': self.signal_len,
                'Cooldown': self.cooldown_period
            },
            'Performance': {
                'Sharpe': float(sharpe) if sharpe else 0.0,
                'TotalReturn': float(total_return),
                'MaxDrawdown': float(max_dd),
                'WinRate': float(win_rate),
                'Trades': total_trades,
                'WinningTrades': winning_trades
            }
        }
        
        # Save to results folder
        results_dir = os.path.join(os.getcwd(), 'results')
        os.makedirs(results_dir, exist_ok=True)
        
        results_file = os.path.join(results_dir, 'summary.json')
        with open(results_file, 'w') as f:
            json.dump(results, f, indent=2)
        
        self.Debug(f"Results saved: Sharpe={sharpe:.3f}, Return={total_return:.2%}, "
                  f"MaxDD={max_dd:.2%}, WinRate={win_rate:.1%}, Trades={total_trades}")
