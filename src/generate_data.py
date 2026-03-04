import pandas as pd
import numpy as np
import os

def generate_data(n_months=120):
    os.makedirs("data", exist_ok=True)

    months = pd.date_range(start="2015-01-01", periods=n_months, freq='M')

    marketing_spend = np.random.normal(50, 10, n_months)
    employees = np.random.randint(50, 150, n_months)
    price_index = np.random.uniform(0.8, 1.2, n_months)

    revenue = (
        200
        + 3 * marketing_spend
        + 1.5 * employees
        + 100 * price_index
        + np.random.normal(0, 20, n_months)
    )

    df = pd.DataFrame({
        "Month": months,
        "MarketingSpend": marketing_spend,
        "Employees": employees,
        "PriceIndex": price_index,
        "Revenue": revenue
    })

    df.to_csv("data/company_data.csv", index=False)
    print("Revenue dataset generated.")

if __name__ == "__main__":
    generate_data()