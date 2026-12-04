from coffee_data import orders, prices, shops

# 1.1 left join: every order stays; matcha has no price -> NaN (and price becomes float)
priced = orders.merge(prices, on="drink", how="left")
n_no_price = priced["price"].isna().sum()
print("1.1) n_no_price:", n_no_price, "| drink:", priced.loc[priced["price"].isna(), "drink"].unique().tolist())
sales = priced.dropna(subset=["price"]).copy()
sales["amount"] = sales["qty"] * sales["price"]
print("orders:", len(orders), "| sales:", len(sales))
print(sales.head())

# 1.2 left keeps all rows (S6 gets NaN city), inner keeps only shops present in both tables
with_left = sales.merge(shops, on="shop_id", how="left")
with_inner = sales.merge(shops, on="shop_id", how="inner")
n_left, n_inner = len(with_left), len(with_inner)
unknown_shops = with_left.loc[with_left["city"].isna(), "shop_id"].unique().tolist()
full = with_inner.copy()
print("\n1.2) n_left:", n_left, "| n_inner:", n_inner, "| lost:", n_left - n_inner, "| unknown_shops:", unknown_shops)
