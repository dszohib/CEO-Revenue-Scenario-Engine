import matplotlib.pyplot as plt
import pandas as pd

def plot_revenue():
    df = pd.read_csv("data/company_data.csv")

    plt.figure()
    plt.plot(df["Month"], df["Revenue"])
    plt.xticks(rotation=45)
    plt.title("Historical Revenue Trend")
    plt.xlabel("Month")
    plt.ylabel("Revenue")
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    plot_revenue()