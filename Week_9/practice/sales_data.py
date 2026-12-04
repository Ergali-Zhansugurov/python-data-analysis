"""Given data of practice Exercise 4 (copied from the notebook). 200 days of sales; rows 15, 75, 150 are unusual."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")

rng = np.random.default_rng(42)
n = 200

sales_data = pd.DataFrame({
    "date": pd.date_range(
        start="2025-01-01",
        periods=n,
        freq="D"
    ),
    "region": rng.choice(
        ["North", "South", "East", "West"],
        size=n
    ),
    "product": rng.choice(
        ["Laptop", "Tablet", "Phone", "Monitor"],
        size=n
    ),
    "advertising": rng.normal(500, 120, size=n).round(2),
    "units_sold": rng.poisson(20, size=n),
    "customer_rating": rng.normal(4.0, 0.5, size=n).clip(1, 5).round(1)
})

product_price = {
    "Laptop": 1200,
    "Tablet": 600,
    "Phone": 800,
    "Monitor": 400
}

sales_data["price"] = sales_data["product"].map(product_price)

sales_data["sales"] = (
    sales_data["units_sold"] * sales_data["price"]
    + sales_data["advertising"] * 3
    + rng.normal(0, 1500, size=n)
).round(2)

sales_data["expenses"] = (
    sales_data["sales"] * rng.uniform(0.55, 0.85, size=n)
).round(2)

sales_data["profit"] = (
    sales_data["sales"] - sales_data["expenses"]
).round(2)

# Add several unusual observations
sales_data.loc[[15, 75, 150], "sales"] *= 2.5
sales_data.loc[[15, 75, 150], "profit"] *= 2.5
