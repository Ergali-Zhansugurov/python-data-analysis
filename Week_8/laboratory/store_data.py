import pandas as pd

pd.set_option("display.width", 120)

# Given data from the notebook: a small online store.
# Traps: order 1009 belongs to customer 99 who does not exist, customers 7 and 8 never ordered,
# order 1004 is cancelled, both orders and customers have a column "status".

customers = pd.DataFrame({
    "customer_id": [1, 2, 3, 4, 5, 6, 7, 8],
    "name": ["Aigerim", "Bekzat", "Dana", "Erlan", "Firuza", "Gulnara", "Hasan", "Ilyas"],
    "city": ["Almaty", "Astana", "Almaty", "Shymkent", "Astana", "Karaganda", "Almaty", "Shymkent"],
    "status": ["gold", "standard", "gold", "standard", "standard", "gold", "standard", "standard"],
})

products = pd.DataFrame({
    "product_id": [101, 102, 103, 104, 105, 106],
    "product_name": ["Laptop", "Headphones", "Notebook", "Pen", "Backpack", "Desk Lamp"],
    "category": ["Electronics", "Electronics", "Stationery", "Stationery", "Accessories", "Home"],
    "price": [450000, 25000, 800, 150, 12000, 9000],
})

orders = pd.DataFrame({
    "order_id": [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010, 1011, 1012],
    "customer_id": [1, 2, 1, 3, 4, 2, 5, 3, 99, 6, 1, 5],
    "order_date": ["2026-01-05", "2026-01-09", "2026-02-03", "2026-02-11", "2026-02-20", "2026-03-02",
                   "2026-03-15", "2026-03-18", "2026-03-21", "2026-04-04", "2026-04-12", "2026-04-25"],
    "status": ["paid", "paid", "paid", "cancelled", "paid", "paid", "paid", "paid", "paid", "paid", "paid", "paid"],
})
orders["order_date"] = pd.to_datetime(orders["order_date"])

order_items = pd.DataFrame({
    "order_id":   [1001, 1001, 1002, 1002, 1003, 1004, 1005, 1006, 1006, 1007, 1008, 1009, 1010, 1011, 1012],
    "product_id": [101,  102,  103,  104,  105,  102,  101,  102,  103,  105,  104,  101,  103,  102,  105],
    "quantity":   [1,    2,    10,   20,   1,    1,    1,    1,    5,    2,    50,   1,    8,    3,    1],
})

if __name__ == "__main__":
    for name, df in [("customers", customers), ("products", products), ("orders", orders), ("order_items", order_items)]:
        print(f"{name:12s} {df.shape}")
    print("\n", orders.head())
