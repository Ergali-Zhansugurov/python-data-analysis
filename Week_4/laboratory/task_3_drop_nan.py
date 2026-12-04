import numpy as np

a = np.array([1, 2, 3, np.nan, 5, 6, 7, np.nan])

# np.isnan gives a boolean mask, ~ inverts it, the mask keeps only real numbers.
# (a != np.nan does not work: nan is not equal even to itself)
print(a[~np.isnan(a)])
