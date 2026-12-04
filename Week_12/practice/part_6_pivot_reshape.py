import numpy as np

from coffee_data import build_full

full = build_full()

# wide (pivot_table with totals "All") -> long (melt) -> wide (pivot)
pt = full.pivot_table(index="city", columns="drink", values="amount", aggfunc="sum",
                      margins=True, fill_value=0, observed=True)
print("pt:\n", pt)

long = (pt.drop(index="All", columns="All")
          .reset_index()
          .melt(id_vars="city", var_name="drink", value_name="amount"))
print("\nlong:\n", long.head())

back = long.pivot(index="city", columns="drink", values="amount")
no_totals = pt.drop(index="All", columns="All")
print("\nsame as pt without totals:", np.allclose(back[no_totals.columns].to_numpy(), no_totals.to_numpy()))
