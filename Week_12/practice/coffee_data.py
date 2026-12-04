"""Given data of Practice 12 (copied from the notebook cell "Given data", seed 12): 2 weeks of March 2026.

Traps: the drink "matcha" is missing in prices, the shop "S6" is missing in shops.
build_full() repeats Part 1 (left join prices -> drop matcha -> amount, inner join shops) for the later parts.
"""
import numpy as np
import pandas as pd

pd.set_option("display.width", 120)

rng = np.random.default_rng(12)
N = 1500

shops = pd.DataFrame({
    "shop_id": ["S1", "S2", "S3", "S4", "S5"],
    "city": ["Almaty", "Almaty", "Astana", "Astana", "Shymkent"],
    "opened": pd.to_datetime(["2019-05-01", "2021-09-15", "2020-03-10", "2022-11-01", "2023-06-20"]),
})
prices = pd.DataFrame({
    "drink": ["espresso", "americano", "latte", "cappuccino", "mocha"],
    "price": [900, 1000, 1300, 1250, 1450],
})
minutes = rng.integers(0, 14, N) * 24 * 60 + rng.integers(8 * 60, 22 * 60, N)
orders = pd.DataFrame({
    "order_time": pd.Timestamp("2026-03-02") + pd.to_timedelta(np.sort(minutes), unit="min"),
    "shop_id": rng.choice(["S1", "S2", "S3", "S4", "S5", "S6"], N, p=[.25, .2, .2, .15, .15, .05]),
    "drink": rng.choice(["espresso", "americano", "latte", "cappuccino", "mocha", "matcha"], N, p=[.2, .2, .25, .2, .1, .05]),
    "size": rng.choice(["S", "M", "L"], N, p=[.3, .45, .25]),
    "qty": rng.integers(1, 4, N),
})


def build_full():
    sales = orders.merge(prices, on="drink", how="left").dropna(subset=["price"]).copy()
    sales["amount"] = sales["qty"] * sales["price"]
    return sales.merge(shops, on="shop_id", how="inner")


if __name__ == "__main__":
    print(orders.head(), "\n")
    print(prices, "\n")
    print(shops)
