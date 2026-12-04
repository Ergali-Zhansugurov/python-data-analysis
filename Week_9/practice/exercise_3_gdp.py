"""Exercise 3: rebuild the "GDP growth rate of a Country" picture with DataFrame.plot()."""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

OUT = Path(__file__).parent / "output"
OUT.mkdir(exist_ok=True)

# values read from the picture
gdp = pd.DataFrame({
    "Year": ["Year1", "Year2", "Year3", "Year4", "Year5"],
    "GDP": [2.6, 2.3, 2.9, 3.0, 3.1],
})

# the syntax the exercise asks for:
ax = gdp.plot(kind="line", x="Year", y="GDP", title="GDP growth rate of a Country", legend=False)

ax.figure.savefig(OUT / "exercise_3_gdp.png", dpi=100, bbox_inches="tight")
plt.show()
