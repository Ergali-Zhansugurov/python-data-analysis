import pandas as pd

from lab_data import build_full, build_ts

# A.1 parts of the day: bins are right-closed -> (7, 11] = 8..11 Morning, (11, 16] Day, (16, 21] Evening
ts = build_ts()
ts["day_part"] = pd.cut(ts.index.hour, bins=[7, 11, 16, 21], labels=["Morning", "Day", "Evening"])
part_city = ts.pivot_table(index="day_part", columns="city", values="amount", aggfunc="sum", observed=True)
part_share = part_city / part_city.sum()          # every column divided by its sum
print("A.1)\n", part_city, "\n\n", part_share.round(3))
print("strongest part of the day:", part_share.idxmax().to_dict())


# A.2 a reusable report used with pipe: df.pipe(report, city) == report(df, city)
def report(df, city, n=3):
    city_df = df[df["city"] == city]
    out = (city_df.groupby("drink")["amount"].sum()
                  .sort_values(ascending=False)
                  .rename("revenue")
                  .reset_index())
    out["share"] = (out["revenue"] / out["revenue"].sum()).round(3)
    return out.head(n)


full = build_full()
reports = {city: full.pipe(report, city) for city in sorted(full["city"].unique())}
for city, table in reports.items():
    print(f"\nA.2) {city}\n", table)
