"""Data of Lab 10. Shared by all exercises. The files lie in Week_10/ (one folder up).

Trap: in items_ordered.xlsx Excel turned some prices into dates:
12.50 -> 1950-12-01, 4.50 -> 1950-04-01, 8.50 -> 1950-08-01, 6.75 -> 1975-06-01.
fix_price() repairs them: price = month + (last two digits of the year) / 100.
"""
import datetime
from pathlib import Path

import pandas as pd

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", None)

DATA = Path(__file__).resolve().parent.parent      # Week_10/

HEADERS = ["symboling", "normalized_losses", "make", "fuel_type", "aspiration",
           "num_doors", "body_style", "drive_wheels", "engine_location",
           "wheel_base", "length", "width", "height", "curb_weight",
           "engine_type", "num_cylinders", "engine_size", "fuel_system",
           "bore", "stroke", "compression_ratio", "horsepower", "peak_rpm",
           "city_mpg", "highway_mpg", "price"]


def fix_price(value):
    # a date like 1950-12-01 means the price 12.50 (month.year)
    if isinstance(value, (pd.Timestamp, datetime.datetime)):
        return value.month + (value.year % 100) / 100
    return float(value)


def load_items():
    items = pd.read_excel(DATA / "items_ordered.xlsx")
    items["price"] = items["price"].map(fix_price)
    # the dates are text like "15-Dec-1999": day - short month name - year
    items["order_date"] = pd.to_datetime(items["order_date"], format="%d-%b-%Y")
    return items


def load_customers():
    return pd.read_excel(DATA / "customers.xlsx")


def load_holidays():
    return pd.read_excel(DATA / "List of Holidays.xlsx")


def load_coasters():
    return pd.read_excel(DATA / "Life is a Rollercoaster.xlsx")


def load_autos():
    # no header in the file -> names=HEADERS; "?" means a missing value -> NaN
    autos = pd.read_csv(DATA / "imports-85.data", header=None, names=HEADERS, na_values="?")
    # in the file the maker is "mercedes-benz", the task lists say "mercedes"
    autos["make"] = autos["make"].replace({"mercedes-benz": "mercedes"})
    return autos


if __name__ == "__main__":
    raw = pd.read_excel(DATA / "items_ordered.xlsx")
    print("raw price column, dtype", raw["price"].dtype)
    print(raw.loc[raw["price"].map(lambda v: isinstance(v, datetime.datetime)), ["item", "price"]])
    items = load_items()
    print("\nafter fix_price:\n", items.loc[raw["price"].map(lambda v: isinstance(v, datetime.datetime)), ["item", "price"]])
    print(items.dtypes)
