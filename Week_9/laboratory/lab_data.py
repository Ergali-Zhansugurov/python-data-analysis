"""Given data of Lab 9 (copied from the notebook cell "Given data"). Shared by all parts.

Traps: tips row 7 has a 240 percent tip (a data entry error, removed in Part 3.1).
"""
from pathlib import Path

import numpy as np
import pandas as pd
import seaborn as sns

sns.set_theme(style="whitegrid")
pd.set_option("display.width", 120)

OUT = Path(__file__).parent / "output"     # every part saves its pictures here
OUT.mkdir(exist_ok=True)

rng = np.random.default_rng(42)

# ---- restaurant bills (like the tips dataset of the lecture) ----
n = 120
day = rng.choice(["Thur", "Fri", "Sat", "Sun"], size=n, p=[0.2, 0.1, 0.35, 0.35])
time = np.where(np.isin(day, ["Sat", "Sun"]), "Dinner", rng.choice(["Lunch", "Dinner"], size=n, p=[0.7, 0.3]))
total_bill = np.round(rng.lognormal(mean=2.9, sigma=0.4, size=n), 2)
tip_pct = np.clip(rng.normal(0.16, 0.04, size=n), 0.05, None)
tips = pd.DataFrame({
    "total_bill": total_bill,
    "tip": np.round(total_bill * tip_pct, 2),
    "smoker": rng.choice(["No", "Yes"], size=n, p=[0.6, 0.4]),
    "day": day,
    "time": time,
    "size": rng.integers(1, 7, size=n),
})
tips.loc[7, "tip"] = round(tips.loc[7, "total_bill"] * 2.4, 2)     # a data entry error: a 240 percent tip
tips["tip_pct"] = tips["tip"] / tips["total_bill"]

# ---- monthly revenue by region, million KZT ----
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
monthly = pd.DataFrame(
    np.round(50 + rng.normal(2, 4, size=(12, 3)).cumsum(axis=0), 1),
    columns=["North", "South", "East"], index=months,
)

# ---- small arrays for Part 1 ----
walk = rng.standard_normal(30).cumsum()          # a random walk
noise = rng.normal(15, 5, size=100)              # values mostly between 0 and 30
xs = np.arange(30)
ys = xs + 3 * rng.standard_normal(30)

# ---- regions of Kazakhstan (Wikipedia table: area km2, population 2009 and 2022) ----
kz = pd.DataFrame(
    [("Abai", "region", 185500, 654423, 610183), ("Aqmola", "region", 146219, 737495, 786012),
     ("Aqtobe", "region", 300629, 757768, 924845), ("Almaty", "city", 682, 1449696, 2147113),
     ("Almaty Region", "region", 105100, 1103237, 1497025), ("Astana", "city", 797, 613006, 1340782),
     ("Atyrau", "region", 118631, 510377, 689674), ("Baikonur", "city", 57, 36175, 34544),
     ("East Kazakhstan", "region", 97700, 742170, 730818), ("Jambyl", "region", 144264, 1022129, 1215482),
     ("Jetisu", "region", 118500, 620593, 698952), ("Karaganda", "region", 239100, 1118036, 1134146),
     ("Kostanay", "region", 196001, 885570, 832445), ("Kyzylorda", "region", 226019, 678794, 830901),
     ("Mangystau", "region", 165642, 485392, 761401), ("North Kazakhstan", "region", 97993, 596535, 534966),
     ("Pavlodar", "region", 124800, 742475, 754829), ("Shymkent", "city", 1163, 730873, 1184113),
     ("Turkistan", "region", 116100, 1738484, 2110502), ("West Kazakhstan", "region", 151339, 598880, 686655),
     ("Ulytau", "region", 188900, 223664, 221014)],
    columns=["region", "kind", "area_km2", "pop_2009", "pop_2022"],
)

if __name__ == "__main__":
    print(tips.shape, monthly.shape, kz.shape)
    print(tips.head())
