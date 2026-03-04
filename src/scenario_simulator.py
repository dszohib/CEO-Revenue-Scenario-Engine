import joblib
import numpy as np

def simulate(marketing, employees, price_index):
    model = joblib.load("models/revenue_model.pkl")
    scaler = joblib.load("models/scaler.pkl")

    scenario = np.array([[marketing, employees, price_index]])
    scenario_scaled = scaler.transform(scenario)

    predicted_revenue = model.predict(scenario_scaled)[0]
    return predicted_revenue

if __name__ == "__main__":
    revenue = simulate(70, 120, 1.05)
    print("Projected Revenue:", round(revenue, 2))