import yfinance as yf
import pandas as pd
import config

def fetch_market_data():
    print(f"Fetching market data for {config.STOCK_TICKER}...")
    data = yf.download(config.STOCK_TICKER, start=config.DATA_START_DATE, end=config.DATA_END_DATE)
    
    # --- DEFINITIVE FIX for MultiIndex ERROR ---
    # Check if columns are a MultiIndex and flatten if they are
    if isinstance(data.columns, pd.MultiIndex):
        data.columns = data.columns.get_level_values(0)
    
    # Now, safely convert column names to lowercase
    data.columns = data.columns.str.lower()
    # --- END OF FIX ---
    
    data.to_csv(config.MARKET_DATA_PATH)
    print(f"✅ Market data saved to {config.MARKET_DATA_PATH}")
    return data