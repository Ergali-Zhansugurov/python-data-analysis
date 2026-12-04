import numpy as np
import pandas as pd

supplier_a = pd.Series([450000, np.nan, 800, np.nan, 12000], index=[101, 102, 103, 104, 105], name="price")
supplier_b = pd.Series([24000, 750, 140, 9500], index=[102, 103, 104, 106], name="price")
print("supplier A:\n", supplier_a)
print("\nsupplier B:\n", supplier_b)

# 4.1 A wins; B only fills A's NaN (102, 104) and adds 106 which A does not have
best_price = supplier_a.combine_first(supplier_b)
print("\n4.1) best price:\n", best_price)

# fillna would fill the gaps too, but would not add product 106
print("\nfor comparison, fillna:\n", supplier_a.fillna(supplier_b))
