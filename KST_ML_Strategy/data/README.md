# Example Training Data Template
# Save your historical data in this format

# Required columns:
# - time: Timestamp (YYYY-MM-DD HH:MM:SS)
# - open: Opening price
# - high: High price
# - low: Low price
# - close: Closing price
# - volume: Trading volume

# Example for BTCUSDT:
# time,open,high,low,close,volume
# 2015-01-01 00:00:00,314.5,315.2,313.8,314.9,125.5
# 2015-01-01 00:01:00,314.9,315.5,314.7,315.1,98.3
# ...

# How to get data:

# 1. From Binance API (for crypto):
"""
from binance.client import Client
import pandas as pd

client = Client()
klines = client.get_historical_klines(
    "BTCUSDT", 
    Client.KLINE_INTERVAL_1MINUTE, 
    "1 Jan 2015", 
    "1 Jan 2020"
)

df = pd.DataFrame(klines, columns=[
    'time', 'open', 'high', 'low', 'close', 'volume',
    'close_time', 'quote_volume', 'trades', 
    'taker_base', 'taker_quote', 'ignore'
])

df['time'] = pd.to_datetime(df['time'], unit='ms')
df = df[['time', 'open', 'high', 'low', 'close', 'volume']]
df.to_csv('BTCUSDT_train.csv', index=False)
"""

# 2. From QuantConnect History API:
"""
In your QCAlgorithm:

def Initialize(self):
    self.symbol = self.AddCrypto("BTCUSDT", Resolution.Minute).Symbol
    history = self.History(self.symbol, timedelta(days=3650), Resolution.Minute)
    history.to_csv('BTCUSDT_train.csv')
"""

# 3. From Yahoo Finance (for stocks):
"""
import yfinance as yf

ticker = yf.Ticker("SPY")
df = ticker.history(period="10y", interval="1h")
df.reset_index(inplace=True)
df.columns = ['time', 'open', 'high', 'low', 'close', 'volume', 'dividends', 'splits']
df = df[['time', 'open', 'high', 'low', 'close', 'volume']]
df.to_csv('SPY_train.csv', index=False)
"""

# Place your data file here with format: SYMBOL_train.csv
# Example: BTCUSDT_train.csv, SPY_train.csv, ETHUSDT_train.csv
