from pathlib import Path

import pandas as pd

from exercise_1_2_sales import Sales, Sales2

CSV_PATH = Path(__file__).parent / "SalesFigures.csv"

# a) Sales2 has the same row labels and a new year -> glue it as a new column.
#    DataFrame.append() was removed in pandas 2.0, pd.concat is used instead.
Sales = pd.concat([Sales, Sales2], axis=1)
print("a)\n", Sales)

# b) transpose: years become rows, sales persons become columns
Sales = Sales.T
print("\nb)\n", Sales)

# c) all sales persons in 2017 (now a row)
print("\nc)\n", Sales.loc[2017])

# d) Yasmin and Vanda in 2017 and 2018
print("\nd)\n", Sales.loc[[2017, 2018], ['Yasmin', 'Vanda']])

# e) Xander in 2016
print("\ne)", Sales.loc[2016, 'Xander'])

# f) new sales person -> new column, values go to years 2014..2018 in order
Sales['Ursula'] = [196.2, 37800, 52000, 78438, 38852]
print("\nf)\n", Sales)

# g) delete the row 2014
Sales = Sales.drop(2014, axis=0)
print("\ng)\n", Sales)

# h) delete the column Zack
Sales = Sales.drop('Zack', axis=1)
print("\nh)\n", Sales)

# i) rename columns
Sales = Sales.rename({'Vanda': 'Vision', 'Yasmin': 'Aladdin'}, axis='columns')
print("\ni)\n", Sales)

# j) change one cell: row 2018, column Xander
Sales.loc[2018, 'Xander'] = 100000
print("\nj)\n", Sales)

# k) only the values, without row and column labels
Sales.to_csv(CSV_PATH, header=False, index=False)
print("\nk) file content:\n" + CSV_PATH.read_text())

# l) the file has no header -> header=None, pandas numbers rows and columns 0, 1, 2...
SalesRetrieved = pd.read_csv(CSV_PATH, header=None)
print("l) read back:\n", SalesRetrieved)
SalesRetrieved.index = Sales.index
SalesRetrieved.columns = Sales.columns
print("\nwith labels:\n", SalesRetrieved)
