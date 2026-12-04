"""Given data of Lab 11: about 6,400 New York taxi rides of March 2019. Shared by all parts.

load_taxis() returns the raw table: pickup and dropoff are TEXT (Task 1.4 converts them).
get_rides() repeats Tasks 1.4 and 2.1 for the later parts: dates, minutes, pickup as a sorted index.

Traps: the dates are text; one ride starts on 2019-02-28 (so March has 6432 of 6433 rows);
New York switches to daylight saving time on 10 March 2019 (2:00 -> 3:00).
"""
from pathlib import Path

import pandas as pd
import seaborn as sns

sns.set_theme(style="whitegrid")
pd.set_option("display.width", 120)

OUT = Path(__file__).parent / "output"       # pictures are saved here
OUT.mkdir(exist_ok=True)


def load_taxis():
    # 1) seaborn's copy (cached in ~/.cache/seaborn after the first download), 2) the same file by URL
    try:
        out = sns.load_dataset("taxis")
    except Exception:
        out = pd.read_csv("https://raw.githubusercontent.com/mwaskom/seaborn-data/master/taxis.csv")
    # keep the raw text: we convert it to dates ourselves in Task 1.4
    out["pickup"] = out["pickup"].astype(str)
    out["dropoff"] = out["dropoff"].astype(str)
    return out


def get_rides():
    df = load_taxis()
    df["pickup"] = pd.to_datetime(df["pickup"])
    df["dropoff"] = pd.to_datetime(df["dropoff"])
    df["minutes"] = (df["dropoff"] - df["pickup"]) / pd.Timedelta(minutes=1)
    return df.set_index("pickup").sort_index()


def get_march():
    return get_rides().loc["2019-03"]
