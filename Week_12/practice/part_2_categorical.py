import pandas as pd

from coffee_data import build_full

full = build_full()

# 2.1 a category stores every label once + a small integer code per row
full["drink"] = full["drink"].astype("category")
drink_cats = list(full["drink"].cat.categories)
first_codes = full["drink"].cat.codes.head().tolist()
print("2.1) drink_cats:", drink_cats)
print("     first 5:", full["drink"].head().tolist(), "-> codes:", first_codes)
mem_obj = full["city"].memory_usage(deep=True)
mem_cat = full["city"].astype("category").memory_usage(deep=True)
print(f"     mem_obj: {mem_obj} | mem_cat: {mem_cat} | {mem_obj / mem_cat:.1f} times smaller")

# 2.2 ordered category: comparisons, max() and the logical order S, M, L
full["size"] = pd.Categorical(full["size"], categories=["S", "M", "L"], ordered=True)
n_not_small = (full["size"] >= "M").sum()
biggest = full["size"].max()
avg_by_size = full.groupby("size", observed=True)["amount"].mean()
print("\n2.2) n_not_small:", n_not_small, "| biggest:", biggest)
print(avg_by_size.round(1))

# 2.3 quartiles: qcut cuts by quantiles; groups are not equal because many amounts are the same
full["amount_q"] = pd.qcut(full["amount"], 4, labels=["Q1", "Q2", "Q3", "Q4"])
bucket_stats = full.groupby("amount_q", observed=True)["amount"].agg(["count", "min", "max"]).reset_index()
print("\n2.3)\n", bucket_stats)

# 2.4 a filter keeps ALL categories; remove_unused_categories drops the empty ones
small = full[full["drink"].isin(["espresso", "americano"])]
cats_before = len(small["drink"].cat.categories)
drink_clean = small["drink"].cat.remove_unused_categories()
cats_after = len(drink_clean.cat.categories)
dummies = pd.get_dummies(drink_clean, dtype=int)          # one 0/1 column per category
print("\n2.4) cats_before:", cats_before, "| cats_after:", cats_after, "| dummies shape:", dummies.shape)
print(dummies.head())
