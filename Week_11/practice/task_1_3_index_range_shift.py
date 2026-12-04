import pandas as pd

from energy_data import load_raw

df = load_raw()

# Task 1. text -> datetime, then the dates become the index
df["timestamp"] = pd.to_datetime(df["timestamp"])
df = df.set_index("timestamp")
print("Task 1) earliest:", df.index.min(), "| latest:", df.index.max())
print(pd.DataFrame({"hour": df.index.hour, "day_name": df.index.day_name()}, index=df.index))

# Task 2. a continuous 3-hour grid; reindex adds the missing times with NaN, ffill takes the last known value
full_range = pd.date_range("2024-01-01 09:00", "2024-01-04 18:00", freq="3h", name="timestamp")
df_full = df.reindex(full_range)
print("\nTask 2) rows before:", len(df), "| after reindex:", len(df_full),
      "| NaN:", df_full["consumption_kwh"].isna().sum())
df_full["consumption_kwh"] = df_full["consumption_kwh"].ffill()
print(df_full.head(10))

# Task 3. shift moves the values one row down; current - previous = change (the same as .diff())
df_full["previous_consumption"] = df_full["consumption_kwh"].shift(1)
df_full["change_kwh"] = df_full["consumption_kwh"] - df_full["previous_consumption"]
largest_increase = df_full["change_kwh"].idxmax()
print("\nTask 3) largest increase at:", largest_increase, "| +", df_full["change_kwh"].max(), "kWh")
print(df_full.head(8))
