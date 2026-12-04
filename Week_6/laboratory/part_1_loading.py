import json
from pathlib import Path

import pandas as pd

pd.set_option('display.width', 200)
pd.set_option('display.max_columns', None)

DATA_DIR = Path(__file__).parent / "data"


def load_sales():
    # parse_dates: the column becomes datetime instead of plain text
    return pd.read_csv(DATA_DIR / "sales.csv", parse_dates=["date"])


def load_customers():
    # read_json would keep "address" as one column with dictionaries inside,
    # json_normalize turns nested fields into columns address.city, address.country
    with open(DATA_DIR / "customers.json") as f:
        raw = json.load(f)
    return pd.json_normalize(raw)


def load_transactions():
    # sheet_name=None -> all sheets at once: {"2023": DataFrame, "2024": ..., "2025": ...}
    sheets = pd.read_excel(DATA_DIR / "transactions.xlsx", sheet_name=None)
    long = pd.concat([df.assign(year=int(name)) for name, df in sheets.items()],
                     ignore_index=True)
    # one row per customer: years become columns tx_2023, tx_2024, tx_2025
    wide = long.pivot(index="customer_id", columns="year", values="transactions")
    return wide.add_prefix("tx_").reset_index().rename_axis(columns=None)


def load_and_merge():
    sales = load_sales()
    customers = load_customers()
    transactions = load_transactions()
    # many sales -> one customer; validate raises an error if that is not true
    merged = (sales.merge(customers, on="customer_id", how="left", validate="many_to_one")
                   .merge(transactions, on="customer_id", how="left", validate="many_to_one"))
    return sales, customers, transactions, merged


if __name__ == "__main__":
    sales, customers, transactions, merged = load_and_merge()

    print("a) sales:", sales.shape, "\n", sales.head(3))
    print("\ncustomers:", customers.shape)
    print("transactions:", transactions.shape)

    print("\nb) normalized customers:\n", customers.head(3))
    print("\ntransactions per customer and year (from 3 Excel sheets):\n", transactions.head(3))

    print("\nc) merged:", merged.shape, "\n", merged.head(3))

    per_country = merged.groupby("address.country").size().sort_values(ascending=False)
    print("\nd) transactions per country:\n", per_country)

    # check with the Excel data: the same numbers from a different source
    check = (transactions.merge(customers, on="customer_id")
                         .groupby("address.country")[["tx_2023", "tx_2024", "tx_2025"]]
                         .sum().sum(axis=1))
    # `check == per_country` fails: == needs the same labels in the same order,
    # sub() matches the labels itself
    print("\nsame numbers from transactions.xlsx:", per_country.sub(check).eq(0).all())
