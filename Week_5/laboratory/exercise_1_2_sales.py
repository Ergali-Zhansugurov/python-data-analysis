import pandas as pd

# ---------- Exercise 1 ----------
# dictionary of lists: keys -> column labels (years), index -> row labels (names)
Sales = pd.DataFrame({2014: [100.5, 150.9, 200.6, 30000, 40000],
                      2015: [12000, 18000, 22000, 30000, 45000],
                      2016: [20000, 50000, 70000, 100000, 125000],
                      2017: [50000, 60000, 70000, 80000, 90000]},
                     index=['Zack', 'Yasmin', 'Xander', 'Walker', 'Vanda'])

# ---------- Exercise 2 ----------
Sales2 = pd.DataFrame({2018: [160000, 110000, 500000, 340000, 900000]},
                      index=['Zack', 'Yasmin', 'Xander', 'Walker', 'Vanda'])


if __name__ == "__main__":
    print("Ex. 1 Sales:\n", Sales)

    print("\na) row labels:", Sales.index.tolist())
    print("b) column labels:", Sales.columns.tolist())
    print("\nc) data types:\n", Sales.dtypes)
    print("\nd) ndim:", Sales.ndim, " shape:", Sales.shape, " size:", Sales.size)
    print("values:\n", Sales.values)
    print("\ne) last two rows:\n", Sales.tail(2))
    print("\nf) first two columns:\n", Sales.iloc[:, :2])
    print("\ng) Sales2:\n", Sales2)
    print("\nh) Sales2 is empty:", Sales2.empty)
