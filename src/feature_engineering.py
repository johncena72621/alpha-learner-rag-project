import pandas as pd
import pandas_ta as ta
from transformers import pipeline
from tqdm import tqdm
from rag_pipeline.query_engine import NewsQueryEngine
import streamlit as st  # We need to import streamlit here for the cache

# --- THIS IS THE FIX ---
# Use Streamlit's cache to load the model only once.
@st.cache_resource
def load_sentiment_model():
    print("Loading FinBERT sentiment model (this will run only once)...")
    sentiment_pipeline = pipeline("sentiment-analysis", model="ProsusAI/finbert")
    print("✅ FinBERT model loaded and cached.")
    return sentiment_pipeline
# --- END OF FIX ---

def create_features(data):
    print("Creating features...")
    df = data.copy()
    df.index = pd.to_datetime(df.index)

    # Calculate all technical indicators
    df.ta.rsi(append=True)
    df.ta.macd(append=True)
    df.ta.bbands(append=True)
    df.ta.sma(length=200, append=True)

    # Load the cached model
    sentiment_pipeline = load_sentiment_model()
    news_engine = NewsQueryEngine()

    def get_sentiment(date):
        query = f"Market news for Reliance on {date}"
        relevant_docs = news_engine.search(query)
        if not relevant_docs or not relevant_docs[0]:
            return 0.0
        results = sentiment_pipeline(relevant_docs)
        score = results[0]['score']
        label = results[0]['label']
        if label == 'positive': return score
        if label == 'negative': return -score
        return 0.0

    dates = df.index
    # The progress bar will now only appear when you run build_features.py
    df['sentiment'] = [get_sentiment(date.strftime('%Y-%m-%d')) for date in dates]
    print("✅ Sentiment features created.")
    
    df.dropna(inplace=True)
    print("✅ All features created successfully.")
    return df