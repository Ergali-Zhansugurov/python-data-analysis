"""Given data of Practice 11: energy consumption of a small company, irregular times, Almaty local time.

load_raw() returns the table as in the notebook (timestamp is text).
build_df_full() repeats Tasks 1-3 for the later tasks: datetime index, 3-hour grid, ffill, shift/change.
"""
from pathlib import Path

import pandas as pd

pd.set_option("display.width", 120)

OUT = Path(__file__).parent / "output"
OUT.mkdir(exist_ok=True)

DATA = {
    "timestamp": [
        "2024-01-01 09:00", "2024-01-01 12:00", "2024-01-01 18:00",
        "2024-01-02 09:00", "2024-01-02 18:00", "2024-01-03 09:00",
        "2024-01-03 12:00", "2024-01-03 15:00", "2024-01-03 18:00",
        "2024-01-04 09:00", "2024-01-04 18:00",
    ],
    "consumption_kwh": [12, 18, 22, 10, 25, 9, 14, 17, 21, 13, 26],
}


def load_raw():
    return pd.DataFrame(DATA)


def build_df_full():
    df = load_raw()
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    df = df.set_index("timestamp")
    full_range = pd.date_range("2024-01-01 09:00", "2024-01-04 18:00", freq="3h", name="timestamp")
    df_full = df.reindex(full_range)
    df_full["consumption_kwh"] = df_full["consumption_kwh"].ffill()
    df_full["previous_consumption"] = df_full["consumption_kwh"].shift(1)
    df_full["change_kwh"] = df_full["consumption_kwh"] - df_full["previous_consumption"]
    return df_full
