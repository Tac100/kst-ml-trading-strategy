#region imports
from AlgorithmImports import *
#endregion

class KnowSureThingStrategy(QCAlgorithm):
    
    def Initialize(self):
        # Set start date, end date, and starting cash
        self.SetStartDate(2020, 1, 1)
        self.SetEndDate(2024, 12, 31)
        self.SetCash(100000)
        
        # Add BTCUSDT crypto pair
        self.symbol = self.AddCrypto("BTCUSDT", Resolution.Minute).Symbol
        self.SetBrokerageModel(BrokerageName.Binance, AccountType.Cash)
        
        # KST Parameters
        self.roc_periods = [10, 15, 20, 30]      # ROC lengths
        self.sma_periods = [10, 10, 10, 15]      # SMA smoothing lengths
        self.signal_period = 9                    # Signal line length
        self.weights = [1, 2, 3, 4]              # KST weights
        
        # Rolling windows to store historical prices for ROC calculation
        max_period = max(self.roc_periods) + max(self.sma_periods) + self.signal_period + 5
        self.price_window = RollingWindow[float](max_period)
        
        # Store KST values for signal line calculation
        self.kst_window = RollingWindow[float](self.signal_period)
        
        # Track previous KST and Signal for crossover detection
        self.previous_kst = None
        self.previous_signal = None
        
        # Warm up period (1-minute resolution for crypto)
        self.SetWarmUp(max_period, Resolution.Minute)
        
    def OnData(self, data):
        # Check if we have data
        if not data.ContainsKey(self.symbol):
            return
            
        # Update price window
        self.price_window.Add(data[self.symbol].Close)
        
        # Wait until we have enough data
        if not self.price_window.IsReady or self.IsWarmingUp:
            return
        
        # Calculate KST
        kst = self.CalculateKST()
        if kst is None:
            return
        
        # Store KST value for signal calculation
        self.kst_window.Add(kst)
        
        # Wait until we have enough KST values for signal line
        if not self.kst_window.IsReady:
            return
        
        # Calculate Signal line (SMA of KST)
        signal = sum([self.kst_window[i] for i in range(self.signal_period)]) / self.signal_period
        
        # Detect crossovers
        if self.previous_kst is not None and self.previous_signal is not None:
            # Long signal: KST crosses above Signal
            if self.previous_kst <= self.previous_signal and kst > signal:
                if not self.Portfolio[self.symbol].IsLong:
                    self.SetHoldings(self.symbol, 1.0)
                    self.Debug(f"BUY: KST crossed above Signal - KST: {kst:.2f}, Signal: {signal:.2f}")
            
            # Short signal: KST crosses below Signal
            elif self.previous_kst >= self.previous_signal and kst < signal:
                if not self.Portfolio[self.symbol].IsShort:
                    self.SetHoldings(self.symbol, -1.0)
                    self.Debug(f"SELL: KST crossed below Signal - KST: {kst:.2f}, Signal: {signal:.2f}")
        
        # Update previous values
        self.previous_kst = kst
        self.previous_signal = signal
        
        # Plot for visualization
        self.Plot("KST", "KST Line", kst)
        self.Plot("KST", "Signal Line", signal)
        self.Plot("KST", "Zero Line", 0)
    
    def CalculateKST(self):
        """Calculate Know Sure Thing indicator"""
        try:
            kst_value = 0
            prices = [self.price_window[i] for i in range(self.price_window.Count)]
            
            # Calculate each ROC component
            for i in range(4):
                roc_period = self.roc_periods[i]
                sma_period = self.sma_periods[i]
                weight = self.weights[i]
                
                # Need enough data for this ROC + its SMA
                if len(prices) < roc_period + sma_period:
                    return None
                
                # Calculate ROC values
                roc_values = []
                for j in range(sma_period):
                    current_price = prices[j]
                    past_price = prices[j + roc_period]
                    if past_price != 0:
                        roc = ((current_price - past_price) / past_price) * 100
                        roc_values.append(roc)
                    else:
                        return None
                
                # Calculate SMA of ROC
                if len(roc_values) == sma_period:
                    sma_roc = sum(roc_values) / sma_period
                    kst_value += sma_roc * weight
                else:
                    return None
            
            return kst_value
            
        except Exception as e:
            self.Debug(f"Error calculating KST: {str(e)}")
            return None
