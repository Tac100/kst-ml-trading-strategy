"""
KST Strategy with Backtesting.py

Simple KST (Know Sure Thing) indicator strategy with beautiful interactive charts!

How to use:
1. Install: pip install backtesting pandas numpy
2. Get data: Download CSV with columns: time,open,high,low,close,volume
3. Run: python backtest_visual.py

Features:
- Interactive HTML charts
- Easy to configure
- Fast backtesting
- KST crossover signals (green = buy, red = sell)
"""

import pandas as pd
import numpy as np
from datetime import datetime
import json
import os

try:
    from backtesting import Backtest, Strategy
    from backtesting.lib import crossover
    from backtesting.test import SMA
except ImportError:
    print("ERROR: backtesting.py not installed!")
    print("Install with: pip install backtesting")
    exit(1)


class KSTStrategy(Strategy):
    """
    Simple KST Crossover Strategy
    
    Buy when KST crosses above signal line (green)
    Sell when KST crosses below signal line (red)
    """
    
    # KST parameters - customize these in params.json
    roc1 = 10
    roc2 = 15
    roc3 = 20
    roc4 = 30
    
    sma1 = 10
    sma2 = 10
    sma3 = 10
    sma4 = 15
    
    signal_period = 9
    
    # Risk management
    position_size = 0.10  # 10% of equity per trade
    stop_loss_atr_mult = 2.0  # Stop loss at 2x ATR
    min_holding_bars = 10  # Hold at least 10 bars
    
    def init(self):
        """Initialize indicators"""
        close = self.data.Close
        
        # Calculate KST components
        # These are calculated but won't be shown on chart
        def make_roc(period):
            def calc(prices):
                return self.calculate_roc(prices, period)
            return calc
        
        # Calculate ROCs (internal only, no display)
        self.roc1_vals = self.I(make_roc(self.roc1), close, plot=False)
        self.roc2_vals = self.I(make_roc(self.roc2), close, plot=False)
        self.roc3_vals = self.I(make_roc(self.roc3), close, plot=False)
        self.roc4_vals = self.I(make_roc(self.roc4), close, plot=False)
        
        # SMA of ROCs (internal only, no display)
        self.sma_roc1 = self.I(SMA, self.roc1_vals, self.sma1, plot=False)
        self.sma_roc2 = self.I(SMA, self.roc2_vals, self.sma2, plot=False)
        self.sma_roc3 = self.I(SMA, self.roc3_vals, self.sma3, plot=False)
        self.sma_roc4 = self.I(SMA, self.roc4_vals, self.sma4, plot=False)
        
        # KST = weighted sum (internal only, no display)
        def calc_kst():
            return (self.sma_roc1 * 1 + self.sma_roc2 * 2 + 
                    self.sma_roc3 * 3 + self.sma_roc4 * 4)
        
        self.kst = self.I(calc_kst, plot=False)
        
        # Signal line (internal only, no display)
        self.signal = self.I(SMA, self.kst, self.signal_period, plot=False)
        
        # ATR for stop loss (internal only, no display)
        def calc_atr():
            return self.calculate_atr(self.data.df)
        
        self.atr = self.I(calc_atr, plot=False)
        
        # Track bars in position
        self.bars_in_position = 0
    
    @staticmethod
    def calculate_roc(prices, period):
        """Calculate Rate of Change"""
        roc = np.full_like(prices, np.nan)
        for i in range(period, len(prices)):
            if prices[i - period] != 0:
                roc[i] = ((prices[i] - prices[i - period]) / prices[i - period]) * 100
        return roc
    
    @staticmethod
    def calculate_atr(df, period=14):
        """Calculate ATR"""
        high = df.High.values
        low = df.Low.values
        close = df.Close.values
        
        atr = np.full_like(high, np.nan)
        
        for i in range(1, len(df)):
            tr1 = high[i] - low[i]
            tr2 = abs(high[i] - close[i-1])
            tr3 = abs(low[i] - close[i-1])
            tr = max(tr1, tr2, tr3)
            
            if i < period:
                atr[i] = tr
            else:
                atr[i] = (atr[i-1] * (period - 1) + tr) / period
        
        return atr
    
    def next(self):
        """Execute on each bar"""
        
        # Skip if indicators not ready
        if np.isnan(self.kst[-1]) or np.isnan(self.signal[-1]):
            return
        
        # Track bars in position
        if self.position:
            self.bars_in_position += 1
        else:
            self.bars_in_position = 0
        
        # Check minimum holding period before exit
        if self.position and self.bars_in_position < self.min_holding_bars:
            return
        
        # Long signal: KST crosses above Signal (green - bullish)
        if crossover(self.kst, self.signal):
            # Close any short position
            if self.position.is_short:
                self.position.close()
            
            # Calculate position size
            size = self.position_size
            
            # Calculate stop loss
            stop_price = self.data.Close[-1] - (self.atr[-1] * self.stop_loss_atr_mult)
            
            # Enter long
            self.buy(size=size, sl=stop_price)
            self.bars_in_position = 0
        
        # Short signal: KST crosses below Signal (red - bearish)
        elif crossover(self.signal, self.kst):
            # Close any long position
            if self.position.is_long:
                self.position.close()
            
            # Calculate position size
            size = self.position_size
            
            # Calculate stop loss
            stop_price = self.data.Close[-1] + (self.atr[-1] * self.stop_loss_atr_mult)
            
            # Enter short
            self.sell(size=size, sl=stop_price)
            self.bars_in_position = 0


def load_data(symbol='BTCUSDT', start_date='2015-01-01', end_date='2025-01-01'):
    """
    Load historical data for backtesting
    
    Returns DataFrame with OHLCV columns
    """
    # Try to load from data folder
    data_file = f'data/{symbol}_backtest.csv'
    
    if not os.path.exists(data_file):
        data_file = f'data/{symbol}_train.csv'
    
    if not os.path.exists(data_file):
        print(f"ERROR: Data file not found: {data_file}")
        print(f"\nPlease provide historical data as CSV with columns:")
        print(f"  time, open, high, low, close, volume")
        return None
    
    print(f"Loading data from {data_file}...")
    df = pd.read_csv(data_file, parse_dates=['time'])
    
    # Rename columns to match backtesting.py requirements
    df = df.rename(columns={
        'time': 'Date',
        'open': 'Open',
        'high': 'High',
        'low': 'Low',
        'close': 'Close',
        'volume': 'Volume'
    })
    
    df = df.set_index('Date')
    
    # Filter date range
    df = df[(df.index >= start_date) & (df.index <= end_date)]
    
    print(f"✓ Loaded {len(df)} bars from {df.index[0]} to {df.index[-1]}")
    
    return df


def run_backtest(data, strategy_params=None):
    """Run backtest with backtesting.py"""
    
    print("\n" + "="*60)
    print("RUNNING BACKTEST")
    print("="*60)
    
    # Create backtest
    bt = Backtest(
        data,
        KSTStrategy,
        cash=100000,
        commission=0.001,  # 0.1% commission
        exclusive_orders=True
    )
    
    # Run with parameters if provided
    if strategy_params:
        stats = bt.run(**strategy_params)
    else:
        stats = bt.run()
    
    # Print results
    print("\n" + "="*60)
    print("BACKTEST RESULTS")
    print("="*60)
    print(stats)
    
    # Plot interactive chart - Clean view with equity curve
    print("\n📊 Generating interactive chart...")
    bt.plot(
        open_browser=True,
        plot_volume=False,          # No volume bars
        plot_pl=False,              # No profit/loss per trade (that black line)
        superimpose=True,           # Show equity curve on main chart
        smooth_equity=False,        # Keep equity curve precise
        relative_equity=False       # Show absolute $ profit
    )
    
    return stats, bt


def optimize_parameters(data, maximize='Sharpe Ratio', n_trials=50):
    """
    Optimize strategy parameters using backtesting.py
    
    This will test different KST parameters to find the best combination
    """
    
    print("\n" + "="*60)
    print(f"OPTIMIZING PARAMETERS (maximize: {maximize})")
    print("="*60)
    
    bt = Backtest(
        data,
        KSTStrategy,
        cash=100000,
        commission=0.001
    )
    
    # Define parameter ranges
    stats = bt.optimize(
        roc1=range(5, 16, 2),
        roc2=range(10, 21, 2),
        roc3=range(15, 31, 3),
        roc4=range(20, 41, 4),
        signal_period=range(5, 16, 2),
        position_size=[0.05, 0.10, 0.15, 0.20],
        stop_loss_atr_mult=[1.5, 2.0, 2.5, 3.0],
        min_holding_bars=[5, 10, 15, 20],
        maximize=maximize,
        constraint=lambda p: (
            p['roc1'] < p['roc2'] < p['roc3'] < p['roc4'] and
            p['Equity Final [$]'] > 100000 and
            p['# Trades'] > 50
        )
    )
    
    print("\n" + "="*60)
    print("OPTIMIZATION RESULTS")
    print("="*60)
    print(stats)
    
    # Save best parameters
    best_params = {
        'roc1': stats._strategy.roc1,
        'roc2': stats._strategy.roc2,
        'roc3': stats._strategy.roc3,
        'roc4': stats._strategy.roc4,
        'signal_period': stats._strategy.signal_period,
        'position_size': stats._strategy.position_size,
        'stop_loss_atr_mult': stats._strategy.stop_loss_atr_mult,
        'min_holding_bars': stats._strategy.min_holding_bars
    }
    
    with open('best_params_backtesting.json', 'w') as f:
        json.dump(best_params, f, indent=2)
    
    print(f"\n✓ Best parameters saved to best_params_backtesting.json")
    
    # Plot optimized strategy
    print("\n📊 Generating chart with optimized parameters...")
    bt.plot(open_browser=True)
    
    return stats


def main():
    """Main entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Backtest KST Strategy with backtesting.py')
    
    parser.add_argument('--symbol', type=str, default='BTCUSDT',
                       help='Trading symbol')
    parser.add_argument('--start', type=str, default='2015-01-01',
                       help='Start date (YYYY-MM-DD)')
    parser.add_argument('--end', type=str, default='2025-01-01',
                       help='End date (YYYY-MM-DD)')
    parser.add_argument('--optimize', action='store_true',
                       help='Run parameter optimization')
    
    args = parser.parse_args()
    
    # Load data
    data = load_data(args.symbol, args.start, args.end)
    
    if data is None:
        return
    
    # Run backtest or optimization
    if args.optimize:
        stats = optimize_parameters(data, maximize='Sharpe Ratio')
    else:
        stats, bt = run_backtest(data)
    
    print("\n" + "="*60)
    print("✓ COMPLETE!")
    print("="*60)
    print("\nInteractive chart opened in your browser!")
    print("\nKey Metrics:")
    print(f"  Return: {stats['Return [%]']:.2f}%")
    print(f"  Sharpe Ratio: {stats['Sharpe Ratio']:.3f}")
    print(f"  Max Drawdown: {stats['Max. Drawdown [%]']:.2f}%")
    print(f"  Win Rate: {stats['Win Rate [%]']:.2f}%")
    print(f"  Total Trades: {stats['# Trades']}")


if __name__ == "__main__":
    main()
