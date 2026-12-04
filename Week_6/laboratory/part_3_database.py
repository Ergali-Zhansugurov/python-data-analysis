import sqlite3
from pathlib import Path

import pandas as pd

from part_1_loading import load_and_merge

OUT_DIR = Path(__file__).parent / "output"
OUT_DIR.mkdir(exist_ok=True)

*_, merged = load_and_merge()

# sqlite3 is built into Python; the database is one file
conn = sqlite3.connect(OUT_DIR / "company.db")

# a) DataFrame -> SQL table; if_exists='replace' recreates it on every run
merged.to_sql("transactions", conn, if_exists="replace", index=False, chunksize=100_000)
print("a) rows in table:", pd.read_sql("SELECT COUNT(*) AS n FROM transactions", conn)["n"][0])

# b) top 5 customers by total purchase value
query = """
    SELECT customer_id, name, SUM(amount) AS total_purchase
    FROM transactions
    GROUP BY customer_id, name
    ORDER BY total_purchase DESC
    LIMIT 5
"""
top5 = pd.read_sql(query, conn)
conn.close()
print("\nb) top 5 customers:\n", top5)

# c) export the result
top5.to_excel(OUT_DIR / "top5_customers.xlsx", index=False)
top5.to_json(OUT_DIR / "top5_customers.json", orient="records", indent=2)
print("\nc) saved top5_customers.xlsx and top5_customers.json")
print((OUT_DIR / "top5_customers.json").read_text())
