import numpy as np

from coffee_data import build_full

full = build_full()

# 4.1 transform returns one value per ROW (same index as full) -> a new column
full["shop_total"] = full.groupby("shop_id")["amount"].transform("sum")
full["share"] = full["amount"] / full["shop_total"]
shares_ok = np.allclose(full.groupby("shop_id")["share"].sum(), 1)
print("4.1) shares_ok:", shares_ok)
print(full[["shop_id", "amount", "shop_total", "share"]].head())

# 4.2 rank and z-score inside every shop
full["rank_in_shop"] = full.groupby("shop_id")["amount"].transform(lambda x: x.rank(ascending=False))


def normalize(x):
    return (x - x.mean()) / x.std()


full["amount_z"] = full.groupby("shop_id")["amount"].transform(normalize)
z_means = full.groupby("shop_id")["amount_z"].mean()
print("\n4.2) z_means (expect ~0):\n", z_means.round(10))

# apply glues the group results and adds shop_id as an EXTRA index level (rows ordered by shop)
applied = full.groupby("shop_id")["amount"].apply(normalize)
print("\ntransform index:", full["amount_z"].index[:3].tolist())
print("apply index:", applied.index[:3].tolist())
