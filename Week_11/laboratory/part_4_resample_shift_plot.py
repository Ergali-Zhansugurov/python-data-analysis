import matplotlib.pyplot as plt
import numpy as np

from taxi_data import OUT, get_march

march = get_march()

# 4.1 rides per day: resample cuts the time axis into days, size() counts rows (0 on empty days)
rides_per_day = march.resample("D").size()
busiest_day = rides_per_day.idxmax()
n_busiest = rides_per_day.max()
print("4.1)", rides_per_day.head(), sep="\n")
print("days:", len(rides_per_day), "| busiest_day:", busiest_day.date(), busiest_day.day_name(), "| n_busiest:", n_busiest)

# 4.2 compare with yesterday: shift(1) puts yesterday's value in today's row; the first day -> NaN
change = rides_per_day / rides_per_day.shift(1) - 1
worst_day = change.idxmin()
print("\n4.2)", change.head().round(3), sep="\n")
print("worst_day:", worst_day.date(), worst_day.day_name(), f"| change: {change.min():.1%}")
print("same as pct_change:", np.allclose(change.dropna(), rides_per_day.pct_change().dropna()))

# 4.3 the same hour of DIFFERENT days goes to one group (24 groups, not 31 days)
by_hour = march.groupby(march.index.hour).size()
peak_hour = by_hour.idxmax()
fare_by_weekday = march.groupby(march.index.dayofweek)["fare"].mean()     # 0 = Monday
print("\n4.3) peak_hour:", peak_hour, "| rides:", by_hour.max())
print(fare_by_weekday.round(2))

# 4.4 a picture for the office
tfig, tax = plt.subplots(1, 2, figsize=(13, 4))
rides_per_day.plot(ax=tax[0], marker="o")
tax[0].set_title("Taxi rides per day, March 2019")
tax[0].set_xlabel("Date")
tax[0].set_ylabel("Rides")
by_hour.plot.bar(ax=tax[1], rot=0)
tax[1].set_title("Rides by hour of day")
tax[1].set_xlabel("Hour")
tax[1].set_ylabel("Rides")
tfig.tight_layout()
tfig.savefig(OUT / "taxi_time.png", dpi=150)
print("\n4.4) saved", OUT / "taxi_time.png")
plt.show()
