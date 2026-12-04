from pathlib import Path

import pandas as pd

DATA = Path(__file__).parent / "data" / "sales_dirty.csv"
OUT_DIR = Path(__file__).parent / "output"
OUT_DIR.mkdir(exist_ok=True)

# a) error_bad_lines was removed in pandas 2.0 -> on_bad_lines.
#    on_bad_lines can be 'error', 'warn', 'skip' or a function (python engine only);
#    the function gets the broken line as a list, returning None drops it.
bad_lines = []


def remember_bad_line(line):
    bad_lines.append(line)
    return None


sales = pd.read_csv(DATA, on_bad_lines=remember_bad_line, engine="python",
                    na_values=["N/A", "?", "missing"], parse_dates=["date"])
print("a) loaded rows:", len(sales), " skipped bad lines:", len(bad_lines))
print("example of a bad line:", bad_lines[0])
print("missing values:\n", sales.isnull().sum())

# b) the median is not affected by very large or small values, unlike the mean
median = sales["amount"].median()
sales["amount"] = sales["amount"].fillna(median)
print(f"\nb) median = {median}, missing amount now: {sales['amount'].isnull().sum()}")

# c) Feather: fast binary format (needs pyarrow and a default 0..n-1 index)
sales.to_feather(OUT_DIR / "sales_clean.feather")
back = pd.read_feather(OUT_DIR / "sales_clean.feather")
print("\nc) saved sales_clean.feather, read back equal:", back.equals(sales))
