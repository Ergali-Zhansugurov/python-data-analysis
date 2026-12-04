import time
from pathlib import Path

import pandas as pd

from part_1_loading import load_and_merge

OUT_DIR = Path(__file__).parent / "output"
OUT_DIR.mkdir(exist_ok=True)

*_, merged = load_and_merge()

# a) save in CSV and Pickle (+ Parquet for comparison)
formats = {
    "CSV": (OUT_DIR / "merged.csv",
            lambda p: merged.to_csv(p, index=False),
            lambda p: pd.read_csv(p, parse_dates=["date"])),
    "Pickle": (OUT_DIR / "merged.pkl",
               lambda p: merged.to_pickle(p),
               lambda p: pd.read_pickle(p)),
    "Parquet": (OUT_DIR / "merged.parquet",
                lambda p: merged.to_parquet(p, index=False),
                lambda p: pd.read_parquet(p)),
}

# b) file size, save time and load time
print(f"{'format':8} {'size, MB':>9} {'save, s':>8} {'load, s':>8}  same data")
for name, (path, save, load) in formats.items():
    start = time.perf_counter()
    save(path)
    save_time = time.perf_counter() - start

    start = time.perf_counter()
    loaded = load(path)
    load_time = time.perf_counter() - start

    size_mb = path.stat().st_size / 1024 / 1024
    print(f"{name:8} {size_mb:9.1f} {save_time:8.2f} {load_time:8.2f}  {loaded.equals(merged)}")

# c) recommendations
print("""
c) Archiving for future analysis -> Parquet (or CSV): compressed, keeps types,
   readable by any language. Pickle depends on the Python/pandas version.
   Sharing with a colleague without Python -> CSV: opens in Excel or any program.
   Fastest reloading inside Python -> Pickle (Parquet is close and smaller).""")
