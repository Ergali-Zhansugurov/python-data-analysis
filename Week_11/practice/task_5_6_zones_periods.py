import pandas as pd

from energy_data import build_df_full

df_full = build_df_full()

# Task 5. attach the zone (Almaty in January 2024 = UTC+6), then convert
df_alm = df_full.tz_localize("Asia/Almaty")
df_utc = df_alm.tz_convert("UTC")
df_ny = df_alm.tz_convert("America/New_York")
print("Task 5)", df_alm.index[:2], df_utc.index[:2], df_ny.index[:2], sep="\n")
gap_hours = (df_alm.index[0].utcoffset() - df_ny.index[0].utcoffset()) / pd.Timedelta(hours=1)
print("Almaty - New York:", gap_hours, "hours")                  # 6 - (-5) = 11
shifted_time = df_alm.index + pd.DateOffset(hours=3)
print("shifted_time:", shifted_time[:3])

# Task 6. the naive index -> hourly periods -> daily periods -> records per day
hourly_periods = df_full.index.to_period("h")
daily_periods = hourly_periods.asfreq("D")
print("\nTask 6)", hourly_periods[:3], daily_periods[:3], sep="\n")
records_per_day = pd.Series(daily_periods).value_counts().sort_index()
print(records_per_day)
