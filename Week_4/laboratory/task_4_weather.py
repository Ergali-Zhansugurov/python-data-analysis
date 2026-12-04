from pathlib import Path

import numpy as np

OUT_DIR = Path(__file__).parent / "weather_output"
OUT_DIR.mkdir(exist_ok=True)

DAYS = 365
CITIES = np.array(["Almaty", "Astana", "Shymkent", "Aktobe", "Karaganda"])
# yearly average temperature and half of the summer-winter difference, °C
AVG_TEMP = np.array([10.0, 3.5, 13.5, 5.5, 4.0])
AMPLITUDE = np.array([14.0, 19.0, 14.0, 18.0, 17.0])

# ---------- Data generation ----------
rng = np.random.default_rng(42)
day = np.arange(DAYS).reshape(DAYS, 1)              # column (365, 1)
# cosine: coldest around 15 January, warmest in the middle of July
season = -np.cos(2 * np.pi * (day - 15) / DAYS)     # (365, 1)
noise = rng.normal(0, 3, size=(DAYS, len(CITIES)))  # (365, 5)
# broadcasting: (5,) + (5,) * (365, 1) + (365, 5) -> (365, 5)
data = np.round(AVG_TEMP + AMPLITUDE * season + noise, 2)
print("data shape:", data.shape)

np.save(OUT_DIR / "weather.npy", data)
np.savetxt(OUT_DIR / "weather.txt", data, fmt="%.2f")
np.savetxt(OUT_DIR / "weather.csv", data, fmt="%.2f", delimiter=",",
           header=",".join(CITIES), comments="")

# ---------- Data loading ----------
data = np.load(OUT_DIR / "weather.npy")

# ---------- Processing (axis=0 -> over 365 days, one value per city) ----------
mins = data.min(axis=0)
maxs = data.max(axis=0)
means = data.mean(axis=0)
stds = data.std(axis=0)
hottest_day = data.argmax(axis=0)   # day index, 0..364
coldest_day = data.argmin(axis=0)

for i, city in enumerate(CITIES):
    print(f"{city:10} min={mins[i]:7.2f} max={maxs[i]:6.2f} mean={means[i]:6.2f} "
          f"std={stds[i]:5.2f} hottest day={hottest_day[i]:3} coldest day={coldest_day[i]:3}")

# z-score: how many standard deviations a day is away from the city's mean
normalized = (data - means) / stds
print("\nz-scores: mean per city =", np.round(normalized.mean(axis=0), 6),
      "std per city =", np.round(normalized.std(axis=0), 6))

# ---------- Advanced ----------
above_avg = data > means                     # (365, 5) bool
cities_above = above_avg.sum(axis=1)         # how many cities per day, (365,)
best_day = cities_above.argmax()
print(f"\nDay with most cities above their average: {best_day} "
      f"({cities_above[best_day]} of {len(CITIES)} cities)")
# argmax returns only the first such day, there can be ties
ties = np.where(cities_above == cities_above.max())[0]
print(f"Days with the same count: {len(ties)}, first ones: {ties[:10]}")

all_below_zero = (data < 0).all(axis=1)      # (365,) bool mask
print(f"\nDays when all cities were below 0°C: {all_below_zero.sum()}")
print("Their indices:", np.where(all_below_zero)[0])

# ---------- Saving results ----------
stats = np.column_stack((CITIES,
                         np.round(mins, 2), np.round(maxs, 2),
                         np.round(means, 2), np.round(stds, 2),
                         hottest_day, coldest_day))
np.savetxt(OUT_DIR / "stats.csv", stats, fmt="%s", delimiter=",",
           header="City,Min,Max,Mean,Std,HottestDay,ColdestDay", comments="")
np.save(OUT_DIR / "weather_normalized.npy", normalized)
print("\nSaved to", OUT_DIR)

DAYS = 365
