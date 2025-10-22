# 🤖 Alpha Learner: An AI-Powered Trading Analysis Engine

[![Python Version](https://img.shields.io/badge/Python-3.11%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub issues](https://img.shields.io/github/issues/YOUR_USERNAME/YOUR_REPOSITORY)](https://github.com/YOUR_USERNAME/YOUR_REPOSITORY/issues)

An open-source AI agent that uses advanced machine learning (XGBoost) and sentiment analysis from financial news to predict stock market movements and backtest trading strategies.

---

## ✨ Core Concept

Alpha Learner is a complete, end-to-end quantitative analysis tool designed to overcome the emotional biases and speed limitations of manual trading. It ingests daily market data, "reads" financial news to gauge market sentiment, and uses a powerful XGBoost model to predict whether a stock's price will go up or down. The entire system is explorable through an interactive Streamlit dashboard, allowing for rapid experimentation and strategy tuning.

![Alpha Learner Dashboard GIF](https://i.imgur.com/YOUR_GIF_URL_HERE.gif)
*(Recommendation: Record a short GIF of your dashboard in action and replace the URL above)*

---

## 🚀 Key Features

* **📈 Automated Data Pipeline:** Daily ingestion of stock market data (OHLCV) using `yfinance`.
* **🧠 Advanced Feature Engineering:** Calculates over a dozen technical indicators like RSI, MACD, Bollinger Bands, and SMAs using `pandas-ta`.
* **📰 RAG-Powered Sentiment Analysis:** Uses a state-of-the-art **FinBERT** model and a Retrieval-Augmented Generation (RAG) pipeline with a `ChromaDB` vector database to analyze financial news and generate a daily sentiment score.
* **🤖 Predictive Modeling with XGBoost:** Employs a powerful `XGBoost` classifier, a best-in-class algorithm for structured data, to predict market direction.
* **📊 Comprehensive Backtesting:** Uses the `backtesting.py` library to simulate the AI's long/short trading strategy, providing detailed performance statistics like Return %, Win Rate, and Sharpe Ratio.
* **🖥️ Interactive Dashboard:** A user-friendly frontend built with `Streamlit` allows for real-time parameter tuning (e.g., buy/sell confidence thresholds) and strategy evaluation on different stocks.
* **⚡ Efficient Caching Workflow:** A "build once, run anytime" workflow separates the slow feature calculation from the fast training and backtesting, enabling instant experimentation.

---

## 🛠️ Tech Stack

* **Core:** Python 3.11+
* **Data & ML:** Pandas, NumPy, Scikit-learn, XGBoost
* **NLP & RAG:** Transformers (Hugging Face), Sentence-Transformers, ChromaDB
* **Financial Data:** yfinance, pandas-ta
* **Backtesting:** backtesting.py
* **Frontend:** Streamlit
* **Package Management:** pip / uv

---

## 🏁 Getting Started

Follow these steps to get the Alpha Learner engine running on your local machine.

### 1. Clone the Repository
```bash
git clone [https://github.com/YOUR_USERNAME/alpha-learner-rag-project.git](https://github.com/YOUR_USERNAME/alpha-learner-rag-project.git)
cd alpha-learner-rag-project

## here is the command line-by-line to run this project

Getting Started
Clone the repository:

Bash

1)git clone https://github.com/your-username/alpha-learner-rag-project.git
cd alpha-learner-rag-project

# Create and activate a virtual environment:

Bash

2)python -m venv venv
.\venv\Scripts\activate

# Install the requirements:

Bash

3)uv pip install -r requirements.txt

# loading data and building database
# NOTE: This step may take some time as it involves downloading data and building the vector database.
Bash

4)python rag_pipeline/build_database.py

# Run the one-time data build:

Bash

5)python build_features.py

# Train the initial model:

Bash

6)python src/main.py

# Launch the dashboard!
# final step to visualize the results and interact with the model via Streamlit.

Bash

7)streamlit run dashboard.py

\\END//
