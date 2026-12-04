import pandas as pd

from store_data import orders

first_part = orders[orders["order_date"] < "2026-03-01"]    # Jan and Feb orders
second_part = orders[orders["order_date"] >= "2026-03-01"]  # Mar and Apr orders
print("parts:", len(first_part), len(second_part))

# 3.1 without ignore_index the old row numbers of orders would stay
all_orders = pd.concat([first_part, second_part], ignore_index=True)
print("\n3.1) all orders, index 0..11:\n", all_orders)

# 3.2 keys add an outer index level with the name of each piece
by_part = pd.concat([first_part, second_part], keys=["early", "late"])
late_orders = by_part.loc["late"]
print("\n3.2) by_part:\n", by_part)
print("\nlate orders:", len(late_orders))

# 3.3 df_a has score, df_b has grade; they share only id and name
df_a = pd.DataFrame({"id": [1, 2, 3], "name": ["Ann", "Bob", "Cid"], "score": [88, 92, 75]})
df_b = pd.DataFrame({"id": [4, 5], "name": ["Dan", "Eva"], "grade": ["A", "B"]})
stacked_outer = pd.concat([df_a, df_b], ignore_index=True)                # join="outer" is the default
stacked_inner = pd.concat([df_a, df_b], join="inner", ignore_index=True)
print("\n3.3) outer (all columns, gaps = NaN):\n", stacked_outer)
print("\ninner (shared columns only):\n", stacked_inner)
