import numpy as np
import pandas as pd

from lab_data import build_ts

# 4.1 time index + partial string indexing
ts = build_ts()
march = ts.loc["2026-03"]
n_march = len(march)
march_revenue = march["amount"].sum()
mondays = (ts.index.dayofweek == 0).sum()                  # Monday = 0
print("4.1) period:", ts.index.min(), "->", ts.index.max())
print("     n_march:", n_march, "| march_revenue:", march_revenue, "| mondays:", mondays)

# 4.2 weekly sales (weeks end on Sunday) and growth with shift
weekly = ts["amount"].resample("W").sum()
growth = (weekly / weekly.shift(1) - 1) * 100
best_week = weekly.idxmax()
worst_growth = growth.idxmin()
print("\n4.2)\n", pd.DataFrame({"weekly": weekly, "growth_%": growth.round(2)}))
print("equals pct_change:", np.allclose(growth.dropna(), weekly.pct_change().dropna() * 100))
print("best_week:", best_week.date(), "| worst_growth:", worst_growth.date(), f"({growth.min():.2f}%)")

# 4.3 week AND city in one groupby
wk_city = ts.groupby([pd.Grouper(freq="W"), "city"])["amount"].sum().unstack()
best_single = wk_city.stack().idxmax()                     # (week, city) of the largest cell
print("\n4.3)\n", wk_city)
print("leader in the last week:", wk_city.iloc[-1].idxmax())
print("best single week:", best_single[1], best_single[0].date(), wk_city.stack().max())

# 4.4 localize first (attach Almaty, UTC+5), then convert to Berlin.
#     Berlin moves to summer time on 29.03.2026 (UTC+1 -> UTC+2), Kazakhstan has no DST -> 4 h, then 3 h
almaty = ts.index.tz_localize("Asia/Almaty")
berlin = almaty.tz_convert("Europe/Berlin")
gap = (ts.index - berlin.tz_localize(None)) / pd.Timedelta("1h")
gap_counts = pd.Series(gap).value_counts()
print("\n4.4)", almaty[:2], berlin[:2], gap_counts, sep="\n")
print("last order with gap 4h:", ts.index[gap == 4].max(), "| first with gap 3h:", ts.index[gap == 3].min())
