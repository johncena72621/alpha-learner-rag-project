import config
from src.data_ingestion import fetch_market_data
from src.feature_engineering import create_features
import os

def build():
    print("--- Starting One-Time Feature Build ---")
    
    market_data = fetch_market_data()
    featured_data = create_features(market_data)
    
    output_dir = "data/featured_data"
    os.makedirs(output_dir, exist_ok=True)
    output_path = f"{output_dir}/{config.STOCK_TICKER}_featured.csv"
    
    featured_data.to_csv(output_path)
    print(f"✅ All features calculated and saved to {output_path}")
    print("You can now run main.py and run_backtest.py instantly.")

if __name__ == "__main__":
    build()