import pandas as pd

from coffee_data import build_full, orders, prices, shops

# from the RAW orders, one chain; inner joins (default) drop matcha and S6
city_week = (
    orders
    .merge(prices, on="drink")
    .merge(shops, on="shop_id")
    .assign(amount=lambda d: d["qty"] * d["price"])
    .set_index("order_time")
    .groupby(["city", pd.Grouper(freq="W")])["amount"].sum()     # weeks end on Sunday
    .unstack()                                                   # weeks -> columns
)
print(city_week)
print("\ntotal equals full:", city_week.to_numpy().sum() == build_full()["amount"].sum())
