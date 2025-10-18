"""
Quick Test Script - Creates sample data and runs backtesting.py

This creates synthetic BTCUSDT data so you can test the visual backtest immediately!
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta

print("Creating sample BTCUSDT data for testing...")

# Create date range
start_date = datetime(2020, 1, 1)
end_date = datetime(2024, 12, 31)
dates = pd.date_range(start=start_date, end=end_date, freq='1H')

# Generate realistic crypto price data
np.random.seed(42)
n = len(dates)

# Starting price
price = 10000.0
prices = []

# Random walk with trend and volatility
for i in range(n):
    # Add trend (upward bias)
    trend = 0.0001
    # Add volatility
    volatility = np.random.randn() * 50
    # Add mean reversion
    mean_reversion = (15000 - price) * 0.0001
    
    price = price + price * trend + volatility + mean_reversion
    price = max(price, 1000)  # Don't go below $1000
    prices.append(price)

prices = np.array(prices)

# Create OHLCV data
data = []
for i, date in enumerate(dates):
    p = prices[i]
    # Create candle
    volatility = np.random.uniform(0.005, 0.02)
    
    open_price = p + np.random.uniform(-p * volatility, p * volatility)
    close_price = p + np.random.uniform(-p * volatility, p * volatility)
    high_price = max(open_price, close_price) + np.random.uniform(0, p * volatility)
    low_price = min(open_price, close_price) - np.random.uniform(0, p * volatility)
    volume = np.random.uniform(100, 1000)
    
    data.append({
        'time': date,
        'open': round(open_price, 2),
        'high': round(high_price, 2),
        'low': round(low_price, 2),
        'close': round(close_price, 2),
        'volume': round(volume, 2)
    })

df = pd.DataFrame(data)

# Save to CSV
output_file = 'data/BTCUSDT_backtest.csv'
df.to_csv(output_file, index=False)

print(f"✓ Created {len(df)} bars of sample data")
print(f"✓ Saved to: {output_file}")
print(f"  Date range: {df['time'].min()} to {df['time'].max()}")
print(f"  Price range: ${df['close'].min():.2f} to ${df['close'].max():.2f}")
print()
print("Now run: py backtest_visual.py")
