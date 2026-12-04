import pandas as pd

from store_data import customers, orders, order_items, products

# 2.1 prediction made before running anything:
# inner: order 1009 has no customer -> 12 - 1 = 11
# left:  every order stays -> 12
# right: 11 matched + customers 7 and 8 without orders -> 13
# outer: 11 + order 1009 + customers 7 and 8 -> 14
predicted = {"inner": 11, "left": 12, "right": 13, "outer": 14}

# 2.2 the real row counts of the four merges
actual_counts = {how: len(pd.merge(orders, customers, on="customer_id", how=how))
                 for how in ["inner", "left", "right", "outer"]}
print("2.1) predicted:", predicted)
print("2.2) actual:   ", actual_counts)
print("prediction correct:", predicted == actual_counts)

# 2.3 many lines -> one product; validate raises an error if a product_id is duplicated in products
items_products = pd.merge(order_items, products, on="product_id", how="left", validate="many_to_one")
print("\n2.3) items + products:", items_products.shape, "\n", items_products.head())

# 2.4 the key has different names; both key columns stay in the result, so cust_id is dropped
customers_renamed = customers.rename(columns={"customer_id": "cust_id"})
m = (pd.merge(orders, customers_renamed, left_on="customer_id", right_on="cust_id",
              suffixes=("_order", "_customer"))
       .drop(columns="cust_id"))
print("\n2.4) left_on / right_on:", m.shape, "\n", m.head())

# 2.5 indicator=True adds "_merge": left_only = only in orders, right_only = only in customers
outer = pd.merge(orders, customers, on="customer_id", how="outer", indicator=True,
                 suffixes=("_order", "_customer"))
# the outer merge adds NaN, so the ids become float -> astype(int)
orders_without_customer = sorted(outer.loc[outer["_merge"] == "left_only", "order_id"].astype(int).tolist())
customers_without_orders = sorted(outer.loc[outer["_merge"] == "right_only", "customer_id"].astype(int).tolist())
print("\n2.5) _merge counts:\n", outer["_merge"].value_counts())
print("orders without customer:", orders_without_customer)
print("customers without orders:", customers_without_orders)

# 2.6 the key of city_info is its INDEX
city_info = pd.DataFrame(
    {"region": ["South", "Capital", "South", "Central"]},
    index=["Almaty", "Astana", "Shymkent", "Karaganda"],
)
with_region = pd.merge(customers, city_info, left_on="city", right_index=True, how="left")
with_region2 = customers.join(city_info, on="city")  # join is a left join on the index of city_info by default
print("\n2.6) customers + region:\n", with_region)
print("merge and join give the same table:", with_region.sort_index().equals(with_region2.sort_index()))
