from sklearn.metrics import mean_squared_error
from src.preprocess import load_data
from xgboost import XGBRegressor
import numpy as np

def evaluate():
    X, y, _ = load_data()

    model = XGBRegressor()
    model.fit(X, y)

    y_pred = model.predict(X)

    rmse = np.sqrt(mean_squared_error(y, y_pred))
    print("RMSE:", round(rmse, 3))

if __name__ == "__main__":
    evaluate()