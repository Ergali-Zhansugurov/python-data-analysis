import pandas as pd

from store_data import customers

index = pd.MultiIndex.from_tuples(
    [("North", "Q1"), ("North", "Q2"), ("North", "Q3"),
     ("South", "Q1"), ("South", "Q3"),
     ("East", "Q1"), ("East", "Q2"), ("East", "Q4")],
    names=["region", "quarter"],
)
rev = pd.Series([120, 135, 150, 90, 110, 70, 80, 95], index=index, name="revenue")   # thousand KZT
print("rev:\n", rev)

# 1.1 [] on a MultiIndex Series selects the outer level
rev_north = rev["North"]
print("\n1.1) North:\n", rev_north)

# 1.2 ":" = every region, "Q1" = value of the inner level
q1 = rev.loc[:, "Q1"]
print("\n1.2) Q1 of every region:\n", q1)

# 1.3 inner level (quarter) -> columns, missing pairs (South Q2, ...) -> 0 instead of NaN
rev_table = rev.unstack(fill_value=0)
print("\n1.3) regions x quarters:\n", rev_table)

# 1.4 two columns become the row index; sort_index keeps selection by level fast
by_city = customers.set_index(["city", "customer_id"]).sort_index()
almaty_customers = by_city.loc["Almaty"]
flat = by_city.reset_index()   # index levels -> ordinary columns again
print("\n1.4) by_city:\n", by_city)
print("\nAlmaty customers:\n", almaty_customers)
print("\nflat columns:", list(flat.columns))
