from lab_data import build_full

full = build_full()

# 3.1 named aggregation: new_name=(column, function)
g = full.groupby(["city", "drink"], observed=True).agg(
    orders=("amount", "size"),
    items=("qty", "sum"),
    revenue=("amount", "sum"),
    avg_check=("amount", "mean"),
)
print("3.1)\n", g)

# 3.2 the city total on every row of g (transform), no loops
g["share_in_city"] = g["revenue"] / g.groupby(level="city")["revenue"].transform("sum")
print("\n3.2) shares per city sum to:\n", g.groupby(level="city")["share_in_city"].sum())

# 3.3 idxmax inside every city returns the label (city, drink) of the maximum
best = g.loc[g.groupby(level="city")["revenue"].idxmax()]
print("\n3.3)\n", best.round(3))
print("leader in Astana:", best.loc["Astana"].index[0])

# 3.4 several functions in one agg; the lambda column is called "<lambda_0>" -> rename
by_size = full.groupby("size")["amount"].agg(["mean", "median", "max", lambda s: s.max() - s.min()])
by_size = by_size.rename(columns={"<lambda_0>": "range"}).reindex(["S", "M", "L"])
top_shops = full.groupby("shop_id")["amount"].sum().nlargest(3)
print("\n3.4)\n", by_size, "\n\ntop_shops:\n", top_shops)
