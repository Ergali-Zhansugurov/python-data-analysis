from pathlib import Path

import pandas as pd

pd.set_option('display.width', 200)
pd.set_option('display.max_columns', None)

DATA = Path(__file__).parent / "data" / "auto-mpg.data"
# the file has no header; column names are from auto-mpg.names on the UCI site
COLUMNS = ['mpg', 'cylinders', 'displacement', 'horsepower', 'weight',
           'acceleration', 'model_year', 'origin', 'car_name']

# 1) columns are separated by any number of spaces/tabs -> sep=r'\s+'
#    missing horsepower is written as '?' -> na_values='?'
autodf = pd.read_csv(DATA, sep=r'\s+', names=COLUMNS, na_values='?')
print("1) shape:", autodf.shape)

# 2) main statistics
print("\n2)\n", autodf.describe())

# 3) first 10 rows
print("\n3)\n", autodf.head(10))

# 4) missing values per column
missing = autodf.isnull().sum()
print("\n4) missing values:\n", missing)
print("columns with missing values:", missing[missing > 0].index.tolist())
print("rows with missing values:\n", autodf[autodf['horsepower'].isnull()])

#    i. previous value (pad). fillna(method='pad') was removed in pandas 3 -> ffill()
filled = autodf.ffill()
print("\n4.i) after ffill, missing:", filled.isnull().sum().sum())
print(filled.loc[[31, 32, 33], ['horsepower', 'car_name']])

#    ii. drop rows with missing values
dropped = autodf.dropna()
print("\n4.ii) rows before:", len(autodf), " after dropna:", len(dropped))

# 5) car with the maximum mileage: idxmax gives the row label of the max
print("\n5)\n", autodf.loc[autodf['mpg'].idxmax()])

# 6) average displacement for each number of cylinders
print("\n6)\n", autodf.groupby('cylinders')['displacement'].mean())

# 7) average number of cylinders
print("\n7)", round(autodf['cylinders'].mean(), 2))

# 8) cars heavier than average: True counts as 1 in sum()
avg_weight = autodf['weight'].mean()
print(f"\n8) average weight {avg_weight:.1f}, cars heavier:",
      (autodf['weight'] > avg_weight).sum())
