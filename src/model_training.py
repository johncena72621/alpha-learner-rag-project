import pandas as pd
import joblib
import config
from sklearn.model_selection import train_test_split
from xgboost import XGBClassifier
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import MinMaxScaler
import numpy as np
import sys

def train_model():
    print("--- Training model with XGBoost (Fast Load) ---")
    
    featured_data_path = f"data/featured_data/{config.STOCK_TICKER}_featured.csv"
    try:
        df = pd.read_csv(featured_data_path, index_col='Date', parse_dates=True)
    except FileNotFoundError:
        print(f"❌ ERROR: Featured data not found at {featured_data_path}.")
        print("Please run the build_features.py script first.")
        sys.exit()
    
    df['target'] = (df['close'].shift(-1) > df['close']).astype(int)
    df.dropna(inplace=True)

    features = [col for col in df.columns if col not in ['open', 'high', 'low', 'close', 'target', 'adj close']]
    
    X = df[features]
    y = df['target']

    scaler = MinMaxScaler()
    X_scaled = scaler.fit_transform(X)
    X = pd.DataFrame(X_scaled, columns=features, index=X.index)

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, shuffle=False)
    
    if len(X_train) == 0:
        print("❌ Not enough data to train. Exiting.")
        return

    scale_pos_weight = np.sum(y_train == 0) / np.sum(y_train == 1)
    model = XGBClassifier(n_estimators=100, random_state=42, scale_pos_weight=scale_pos_weight, use_label_encoder=False, eval_metric='logloss')
    model.fit(X_train, y_train)

    feature_importances = pd.Series(model.feature_importances_, index=features)
    print("\n--- Feature Importances (Top 10) ---")
    print(feature_importances.sort_values(ascending=False).head(10))

    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)
    print(f"\nModel Accuracy on Test Set: {accuracy * 100:.2f}%")

    joblib.dump({'model': model, 'scaler': scaler}, config.MODEL_SAVE_PATH)
    print(f"✅ XGBoost Model and scaler saved to {config.MODEL_SAVE_PATH}")

if __name__ == '__main__':
    train_model()