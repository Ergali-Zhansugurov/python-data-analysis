import pandas as pd

pd.set_option("display.width", 200)

# the table from the picture in the notebook
orders = pd.DataFrame({
    "ord_no": [70001, 70009, 70002, 70004, 70007, 70005, 70008, 70010, 70003, 70012, 70011, 70013],
    "purch_amt": [150.5, 270.65, 65.26, 110.5, 948.5, 2400.6, 5760, 1983.43, 2480.4, 250.45, 75.29, 3045.6],
    "ord_date": pd.to_datetime(["2012-10-05", "2012-09-10", "2012-10-05", "2012-08-17", "2012-09-10", "2012-07-27",
                                "2012-09-10", "2012-10-10", "2012-10-10", "2012-06-27", "2012-08-17", "2012-04-25"]),
    "customer_id": [3005, 3001, 3002, 3009, 3005, 3007, 3002, 3004, 3009, 3008, 3003, 3002],
    "salesman_id": [5002, 5005, 5001, 5003, 5002, 5001, 5001, 5006, 5003, 5002, 5007, 5001],
})
print(orders, "\n")

print(f"1) total purchase amount: {orders['purch_amt'].sum():.2f}")       # 17541.18
print("2) average purchase amount:", orders["purch_amt"].mean())         # 1461.765
print("3) number of salesmen:", orders["salesman_id"].nunique())         # 6 (count() would give 12 rows)
print(f"4) maximum purchase amount: {orders['purch_amt'].max():.2f}")     # 5760.00
print("5) minimum purchase amount:", orders["purch_amt"].min())          # 65.26

# all five in one agg call: a dict {column: [functions]}; NaN where a function was not asked for a column
print("\none agg call:\n", orders.agg({"purch_amt": ["sum", "mean", "max", "min"], "salesman_id": ["nunique"]}))
