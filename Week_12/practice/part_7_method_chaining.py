from coffee_data import build_full

full = build_full()

# the given steps
t = full.copy()
t = t.dropna(subset=["city"])
t = t.query("qty > 1")
t = t.assign(amount_k=t["amount"] / 1000)
t = t.sort_values("amount_k", ascending=False)
step_result = t[["order_time", "city", "drink", "amount_k"]].head(5)

# 7.1 the same as ONE chain; lambda d: ... sees the table as it is at this step of the chain
chain_result = (
    full
    .dropna(subset=["city"])
    .query("qty > 1")
    .assign(amount_k=lambda d: d["amount"] / 1000)
    .sort_values("amount_k", ascending=False)
    .filter(["order_time", "city", "drink", "amount_k"])
    .head(5)
)
print("7.1)\n", chain_result)
print("equals step_result:", chain_result.equals(step_result))


# 7.2 own steps in a chain with pipe: df.pipe(f, arg) == f(df, arg)
def revenue_by(df, key):
    return df.groupby(key, observed=True)["amount"].sum().sort_values(ascending=False)


def share_of_total(s):
    return s / s.sum()


report = full.pipe(revenue_by, "city").pipe(share_of_total).round(3)
top_city = report.idxmax()
print("\n7.2)\n", report, "\ntop_city:", top_city)
