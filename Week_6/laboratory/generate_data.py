"""Creates the input files for Parts 1-4 (the task does not provide them):
data/sales.csv, data/customers.json, data/transactions.xlsx, data/sales_dirty.csv
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd

DATA_DIR = Path(__file__).parent / "data"
DATA_DIR.mkdir(exist_ok=True)

N_CUSTOMERS = 1_000
N_SALES = 1_000_000
rng = np.random.default_rng(42)

# ---------- customers.json: nested address and contact ----------
CITIES = {"Kazakhstan": ["Almaty", "Astana", "Shymkent"],
          "Germany": ["Berlin", "Munich"],
          "USA": ["New York", "Chicago"],
          "Japan": ["Tokyo", "Osaka"],
          "Turkey": ["Istanbul"]}
countries = rng.choice(list(CITIES), size=N_CUSTOMERS)
customers = []
for customer_id, country in enumerate(countries, start=1):
    customers.append({
        "customer_id": customer_id,
        "name": f"Customer {customer_id}",
        "address": {"city": str(rng.choice(CITIES[country])), "country": str(country)},
        "contact": {"email": f"customer{customer_id}@example.com"},
    })
(DATA_DIR / "customers.json").write_text(json.dumps(customers, indent=2))

# ---------- sales.csv: one row = one transaction ----------
PRODUCTS = np.array(["Laptop", "Phone", "Headphones", "Monitor", "Keyboard", "Mouse"])
PRICES = np.array([900.0, 600.0, 80.0, 250.0, 45.0, 20.0])
product_idx = rng.integers(0, len(PRODUCTS), N_SALES)
quantity = rng.integers(1, 5, N_SALES)
sales = pd.DataFrame({
    "sale_id": np.arange(1, N_SALES + 1),
    "customer_id": rng.integers(1, N_CUSTOMERS + 1, N_SALES),
    "date": pd.Timestamp("2023-01-01") + pd.to_timedelta(rng.integers(0, 3 * 365, N_SALES), unit="D"),
    "product": PRODUCTS[product_idx],
    "quantity": quantity,
    "amount": np.round(PRICES[product_idx] * quantity, 2),
})
sales.to_csv(DATA_DIR / "sales.csv", index=False)

# ---------- transactions.xlsx: 3 sheets (one per year), transactions per customer ----------
sales["year"] = sales["date"].dt.year
with pd.ExcelWriter(DATA_DIR / "transactions.xlsx") as writer:
    for year, part in sales.groupby("year"):
        summary = (part.groupby("customer_id")
                       .agg(transactions=("sale_id", "count"), total_amount=("amount", "sum"))
                       .reset_index())
        summary.to_excel(writer, sheet_name=str(year), index=False)

# ---------- sales_dirty.csv: missing values and lines with extra delimiters ----------
lines = sales.drop(columns="year").head(2_000).to_csv(index=False).splitlines()
header, rows = lines[0], lines[1:]
for i in rng.choice(len(rows), 60, replace=False):          # empty amount
    rows[i] = rows[i].rsplit(",", 1)[0] + ","
for i in rng.choice(len(rows), 20, replace=False):          # "N/A" instead of a number
    rows[i] = rows[i].rsplit(",", 1)[0] + ",N/A"
for i in rng.choice(len(rows), 15, replace=False):          # extra delimiters
    rows[i] = rows[i] + ",,oops"
(DATA_DIR / "sales_dirty.csv").write_text("\n".join([header] + rows) + "\n")

for f in sorted(DATA_DIR.iterdir()):
    print(f"{f.name:20} {f.stat().st_size / 1024 / 1024:8.2f} MB")
