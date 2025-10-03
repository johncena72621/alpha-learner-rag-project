import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
import joblib
from backtesting import Backtest, Strategy
import config
import sys

# --- Page Configuration ---
st.set_page_config(layout="wide", page_title="Alpha Learner Dashboard")

# --- Main App Logic ---
st.title("🤖 Alpha Learner Trading AI Dashboard")
st.info("This dashboard allows you to backtest your AI model. Use the sidebar to adjust parameters and see how they affect the strategy's performance.")

# --- Sidebar for User Inputs ---
st.sidebar.header("Strategy Parameters")
ticker = st.sidebar.text_input("Stock Ticker", value="RELIANCE.NS")
buy_thresh = st.sidebar.slider("Buy Confidence Threshold", 0.50, 0.90, 0.51, 0.01)
sell_thresh = st.sidebar.slider("Sell Confidence Threshold", 0.50, 0.90, 0.51, 0.01)

if st.sidebar.button("Run Backtest"):
    with st.spinner("Loading model and data..."):
        try:
            config.STOCK_TICKER = ticker
            model_path = f"models/{config.STOCK_TICKER}_trading_model.joblib"
            featured_data_path = f"data/featured_data/{config.STOCK_TICKER}_featured.csv"

            saved_dict = joblib.load(model_path)
            model = saved_dict['model']
            scaler = saved_dict['scaler']

            featured_data = pd.read_csv(featured_data_path, index_col='Date', parse_dates=True)

        except FileNotFoundError:
            st.error(f"Data or model file for {ticker} not found. Please run build_features.py and src/main.py for this ticker first.")
            st.stop()

    with st.spinner("Running backtest simulation... This may take a moment."):
        class MLStrategy(Strategy):
            buy_threshold = buy_thresh
            sell_threshold = sell_thresh

            def init(self):
                self.model = model
                self.scaler = scaler
                self.features = [col for col in featured_data.columns if col not in ['open', 'high', 'low', 'close', 'target', 'adj close']]

            def next(self):
                current_date = self.data.index[-1]
                if current_date not in featured_data.index: return

                current_features = featured_data.loc[current_date][self.features]
                if current_features.isnull().any(): return

                features_to_scale = pd.DataFrame([current_features.values], columns=self.features)
                scaled_features = self.scaler.transform(features_to_scale)

                prediction_proba = self.model.predict_proba(scaled_features)[0]
                down_probability, up_probability = prediction_proba

                if self.position.is_long:
                    if down_probability > self.sell_threshold: self.position.close()
                elif self.position.is_short:
                    if up_probability > self.buy_threshold: self.position.close()
                else:
                    if up_probability > self.buy_threshold: self.buy()
                    elif down_probability > self.sell_threshold: self.sell()

        backtest_data = featured_data.copy()
        backtest_data.rename(columns={'open': 'Open', 'high': 'High', 'low': 'Low', 'close': 'Close', 'volume': 'Volume'}, inplace=True)

        bt = Backtest(backtest_data, MLStrategy, cash=100000, commission=.002)
        stats = bt.run()

        plot_filename = 'backtest_plot.html'
        bt.plot(filename=plot_filename, open_browser=False)

        with open(plot_filename, 'r', encoding='utf-8') as f:
            html_string = f.read()

    st.header("Backtest Results")
    st.write(stats)

    st.header("Equity Curve & Trades")
    # --- THIS IS THE FIX ---
    # The function call is now corrected to components.html()
    components.html(html_string, height=600, scrolling=True)
    # --- END OF FIX ---

    # (The debug view code was removed in the last version, can be added back if needed)

else:
    st.write("Enter parameters in the sidebar and click 'Run Backtest' to see the results.")