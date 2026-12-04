import pandas as pd

sales_long = pd.DataFrame({
    "month":    ["2026-01"] * 3 + ["2026-02"] * 3 + ["2026-03"] * 3,
    "category": ["Electronics", "Stationery", "Accessories"] * 3,
    "revenue":  [550, 9, 12, 25, 4, 12, 475, 40, 24],     # thousand KZT
})
print("long:\n", sales_long)

# 5.1 long -> wide: one row per month, one column per category
wide = sales_long.pivot(index="month", columns="category", values="revenue")
print("\n5.1) wide:\n", wide)

# 5.2 wide -> long; melt works with columns, so month goes back from the index first
melted = pd.melt(wide.reset_index(), id_vars="month", var_name="category", value_name="revenue")
print("\n5.2) melted:\n", melted)

# 5.3 pivot is the same as set_index + unstack
multi = sales_long.set_index(["month", "category"])["revenue"]
from_multi = multi.unstack()
print("\n5.3) Series with MultiIndex:\n", multi)
print("\nunstack:\n", from_multi)
print("same as wide:", from_multi.equals(wide))

# 5.4 round trip: wide -> long -> wide
back = melted.pivot(index="month", columns="category", values="revenue")
print("\n5.4) back:\n", back)
print("same as wide:", back.equals(wide))
