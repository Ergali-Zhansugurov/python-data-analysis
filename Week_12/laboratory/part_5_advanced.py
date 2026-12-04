import pandas as pd

from lab_data import build_full

full = build_full()

# 5.1 category: every label stored once + int8 code per row; few unique values, many rows -> saving
cat_df = full.copy()
for col in ["city", "drink", "payment"]:
    cat_df[col] = cat_df[col].astype("category")
mem_before = full.memory_usage(deep=True).sum()
mem_after = cat_df.memory_usage(deep=True).sum()
print(f"5.1) mem_before: {mem_before:,} | mem_after: {mem_after:,} | saving: {(1 - mem_after / mem_before) * 100:.1f}%")

# 5.2 ordered category and quartiles
cat_df["size"] = pd.Categorical(cat_df["size"], categories=["S", "M", "L"], ordered=True)
n_not_small = (cat_df["size"] >= "M").sum()
cat_df["amount_q"] = pd.qcut(cat_df["amount"], 4, labels=["Q1", "Q2", "Q3", "Q4"])
q_stats = cat_df.groupby("amount_q", observed=True).agg(mean_qty=("qty", "mean"), orders=("qty", "size"))
print("\n5.2) n_not_small:", n_not_small, "\n", q_stats)

# 5.3 MultiIndex
rev = cat_df.groupby(["city", "drink"], observed=True)["amount"].sum()
astana_latte = rev.loc[("Astana", "latte")]
wide = rev.unstack()
swapped = rev.swaplevel().sort_index()
latte_all = swapped.loc["latte"]
print("\n5.3) astana_latte:", astana_latte, "\n", wide, "\n\nlatte_all:\n", latte_all)

# 5.4 one chain, no intermediate variables
top3 = (
    full
    .query("payment == 'kaspi' and qty > 1")
    .assign(amount_k=lambda d: d["amount"] / 1000)
    .groupby("shop_id")["amount_k"].sum()
    .sort_values(ascending=False)
    .head(3)
    .pipe(lambda s: s.round(2))
)
print("\n5.4)\n", top3)
