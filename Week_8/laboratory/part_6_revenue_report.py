from store_data import customers, orders, order_items, products


def build_full(how="left"):
    # 6.1 left join on customers keeps order 1009 of the unknown customer 99;
    #     suffixes because "status" exists in orders and in customers
    full = (
        order_items
        .merge(products, on="product_id")
        .merge(orders, on="order_id")
        .merge(customers, on="customer_id", how=how, suffixes=("_order", "_customer"))
    )
    full["revenue"] = full["quantity"] * full["price"]
    # copy(): a separate table, not a view of the filtered one
    return full[full["status_order"] == "paid"].copy()


if __name__ == "__main__":
    full = build_full()
    print("6.1) full:", full.shape, "| total revenue:", full["revenue"].sum())
    print(full[["order_id", "product_name", "quantity", "price", "revenue", "name", "city"]])

    # 6.2 its own replacement value for each column; pivot_table sums repeated (city, category) pairs
    full_clean = full.fillna({"city": "Unknown", "name": "Unknown"})
    report = full_clean.pivot_table(index="city", columns="category", values="revenue",
                                    aggfunc="sum", fill_value=0)
    print("\n6.2) revenue by city and category:\n", report)

    # 6.3 best customers
    top_customers = full_clean.groupby("name")["revenue"].sum().sort_values(ascending=False)
    print("\n6.3) top customers:\n", top_customers)

    # defense question 7: how="inner" loses order 1009 (customer 99 does not exist)
    inner = build_full(how="inner")
    print(f"\nlive demo: left  -> {len(full)} rows, revenue {full['revenue'].sum()}")
    print(f"           inner -> {len(inner)} rows, revenue {inner['revenue'].sum()}")
