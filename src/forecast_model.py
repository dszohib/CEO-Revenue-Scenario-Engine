from xgboost import XGBRegressor
from src.preprocess import load_data
import joblib
import os

def train():
    X, y, scaler = load_data()

    model = XGBRegressor(n_estimators=200, max_depth=4, learning_rate=0.05)
    model.fit(X, y)

    os.makedirs("models", exist_ok=True)
    joblib.dump(model, "models/revenue_model.pkl")
    joblib.dump(scaler, "models/scaler.pkl")

    print("Revenue forecasting model trained.")

if __name__ == "__main__":
    train()