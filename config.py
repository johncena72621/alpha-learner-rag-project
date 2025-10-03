# Stock Market Settings
STOCK_TICKER = "RELIANCE.NS" # Stock symbol for Reliance Industries on NSE
DATA_START_DATE = "2020-01-01"
DATA_END_DATE = "2025-09-28" # Updated to today's date

# File Path Settings
MARKET_DATA_PATH = f"data/market_data/{STOCK_TICKER}.csv"
TEXT_DATA_PATH = "data/text_data/news_articles.json"
VECTOR_DB_PATH = "vector_db"
MODEL_SAVE_PATH = f"models/{STOCK_TICKER}_trading_model.joblib"

# RAG Pipeline Settings
VECTOR_DB_COLLECTION_NAME = "market_news"
EMBEDDING_MODEL = 'all-MiniLM-L6-v2'