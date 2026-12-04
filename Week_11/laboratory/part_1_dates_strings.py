from datetime import datetime, timedelta

import pandas as pd
from dateutil.parser import parse

from taxi_data import load_taxis

# 1.1 Python dates and timedelta
t1 = datetime.strptime("10/03/2019 21:45", "%d/%m/%Y %H:%M")   # day / month / year hour:minute
t2 = t1 + timedelta(hours=1, minutes=45)
t2_text = t2.strftime("%Y-%m-%d %H:%M")
days_left = (datetime(2019, 3, 31) - t1).days                  # a timedelta; .days = only the full days
print("1.1) t1:", t1, "| t2:", t2, "| t2_text:", t2_text)
print("     days_left:", days_left, "| the whole difference:", datetime(2019, 3, 31) - t1)

# 1.2 guessing the format: "3/10/2019" is 10 March in the USA and 3 October in Europe
us_month = parse("3/10/2019").month                    # month first (default) -> 3
eu_month = parse("3/10/2019", dayfirst=True).month     # day first -> 10
evening_hour = parse("March 10, 2019 9:30 PM").hour    # 9:30 PM = 21:30
print("\n1.2) us_month:", us_month, "| eu_month:", eu_month, "| evening_hour:", evening_hour)

# 1.3 a missing value of dates is NaT (Not a Time)
idx = pd.to_datetime(["2019-03-01 08:00", "2019-03-02 09:30", None])
n_nat = pd.isnull(idx).sum()
print("\n1.3)", idx, "\n     n_nat:", n_nat)

# 1.4 the taxi table: text -> dates
df = load_taxis()
print("\n1.4) before:\n", df.dtypes[["pickup", "dropoff"]])
df["pickup"] = pd.to_datetime(df["pickup"])
df["dropoff"] = pd.to_datetime(df["dropoff"])
# date - date = Timedelta; Timedelta / one minute = a number of minutes
df["minutes"] = (df["dropoff"] - df["pickup"]) / pd.Timedelta(minutes=1)
avg_minutes = df["minutes"].mean()
print("after:\n", df.dtypes[["pickup", "dropoff", "minutes"]])
print(f"avg_minutes: {avg_minutes:.2f}")
print(df[["pickup", "dropoff", "minutes"]].head())
