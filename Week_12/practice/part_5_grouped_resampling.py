import pandas as pd

from coffee_data import build_full

full = build_full()

# 5.1 revenue per day: time index + resample
daily = full.set_index("order_time").resample("D")["amount"].sum()
best_day = daily.idxmax()
print("5.1)\n", daily)
print("best_day:", best_day.date(), best_day.day_name(), "|", daily.max())

# 5.2 shop AND day in one groupby: pd.Grouper(freq="D") cuts the time index inside the groupby
shop_day = full.set_index("order_time").groupby(["shop_id", pd.Grouper(freq="D")])["amount"].sum()
shop_day_df = shop_day.reset_index()
best_pair = shop_day.idxmax()
print("\n5.2)\n", shop_day_df.head())
print("best_pair:", best_pair, "|", shop_day.max())
