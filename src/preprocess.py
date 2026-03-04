import pandas as pd
from sklearn.preprocessing import StandardScaler

def load_data():
    df = pd.read_csv("data/company_data.csv")
    X = df[["MarketingSpend", "Employees", "PriceIndex"]]
    y = df["Revenue"]

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    return X_scaled, y, scaler