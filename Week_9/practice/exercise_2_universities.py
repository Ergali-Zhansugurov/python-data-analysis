"""Exercise 2: number of courses per stream at 4 universities, stored in a CSV, shown as a bar plot.

The numbers in universities.csv are an EXAMPLE: replace names and numbers with real data you collected.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

HERE = Path(__file__).parent
OUT = HERE / "output"
OUT.mkdir(exist_ok=True)

uni = pd.read_csv(HERE / "universities.csv")
print(uni)

# x = the column with the names; every other column becomes one bar per university
ax = uni.plot(kind="bar", x="University", rot=0, figsize=(8, 5),
              color=["tab:blue", "tab:orange", "tab:green"], edgecolor="black")
ax.set(title="Number of courses by stream", xlabel="University", ylabel="Number of courses")
ax.legend(title="Stream")

ax.figure.savefig(OUT / "exercise_2_universities.png", dpi=100, bbox_inches="tight")
plt.show()
