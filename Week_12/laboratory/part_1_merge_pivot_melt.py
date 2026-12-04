import numpy as np

from lab_data import orders, prices, shops

# 1.1 left join keeps every order; matcha gets NaN price
priced = orders.merge(prices, on="drink", how="left")
n_no_price = priced["price"].isna().sum()
print("1.1) n_no_price:", n_no_price, "| drink:", priced.loc[priced["price"].isna(), "drink"].unique().tolist())
sales = priced.dropna(subset=["price"]).copy()
sales["amount"] = sales["qty"] * sales["price"]
print("orders:", len(orders), "| sales:", len(sales))

# 1.2 left vs inner: 138 orders of S6 (4.9 %) have no city -> lost in the inner join.
#     OK for a report by city (no city to put them in), but the chain total is understated
with_left = sales.merge(shops, on="shop_id", how="left")
with_inner = sales.merge(shops, on="shop_id", how="inner")
n_left, n_inner = len(with_left), len(with_inner)
unknown_shops = with_left.loc[with_left["city"].isna(), "shop_id"].unique().tolist()
full = with_inner.copy()
print("\n1.2) n_left:", n_left, "| n_inner:", n_inner, "| lost:", n_left - n_inner, "| unknown_shops:", unknown_shops)

# 1.3 pivot table with totals (row and column "All"); drop "All" before idxmax
pt = full.pivot_table(index="city", columns="drink", values="amount", aggfunc="sum", fill_value=0, margins=True)
best_city = pt["All"].drop("All").idxmax()
best_drink = pt.loc["All"].drop("All").idxmax()
print("\n1.3)\n", pt)
print("best_city:", best_city, "| best_drink:", best_drink)

# 1.4 wide -> long -> wide
long_df = (pt.drop(index="All", columns="All")
             .reset_index()
             .melt(id_vars="city", var_name="drink", value_name="amount"))
top3 = long_df.nlargest(3, "amount")
back = long_df.pivot(index="city", columns="drink", values="amount")
no_totals = pt.drop(index="All", columns="All")
print("\n1.4) long_df:", long_df.shape, "\ntop3:\n", top3)
print("same values as pt:", np.allclose(back[no_totals.columns].to_numpy(), no_totals.to_numpy()))
