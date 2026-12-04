from lab_data import load_customers, load_items

items = load_items()
customers = load_customers()

# 1. maximum price of any item                                    // 1250.00
print(f"1) max price: {items['price'].max():.2f}")

# 2. average price of the items ordered in December               // 174.312500
dec = items[items["order_date"].dt.month == 12]
print("\n2) December orders:\n", dec[["order_date", "item", "price"]])
print(f"average: {dec['price'].mean():.6f}")

# 3. number of rows                                               // 32
print("\n3) rows:", len(items))                     # or items.shape[0]

# 4. the lowest price of a tent                                   // 79.99
print("\n4) cheapest tent:", items.loc[items["item"] == "Tent", "price"].min())

# 5. number of people in each state (the answer key has a typo "Sourth Carolina")
print("\n5) people per state:\n", customers.groupby("state").size())
# the same: customers["state"].value_counts().sort_index()

# 6. max and min price of every item: one group per item
print("\n6) max / min per item:\n", items.groupby("item")["price"].agg(["max", "min"]))

# 7. number of orders and their sum per customer (sum of price, not price * quantity, as in the answer key)
print("\n7) orders per customer:\n", items.groupby("customerid")["price"].agg(orders="count", total="sum"))
