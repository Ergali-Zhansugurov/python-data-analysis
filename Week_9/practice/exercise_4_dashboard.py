"""Exercise 4: one 2x2 dashboard for sales_data (scatter, histogram, box plot, heatmap; no line or bar plots)."""
from pathlib import Path

import matplotlib.pyplot as plt
import seaborn as sns

from sales_data import sales_data

OUT = Path(__file__).parent / "output"
OUT.mkdir(exist_ok=True)

# Task 1: correlation matrix of the numeric columns
numeric_columns = ["advertising", "units_sold", "price", "sales", "expenses", "profit", "customer_rating"]
correlation_matrix = sales_data[numeric_columns].corr()
print(correlation_matrix.round(2).to_string())

# Task 2: the four panels
fig, axes = plt.subplots(2, 2, figsize=(15, 11))

# A. advertising vs sales; colour = product, point size = units_sold
sns.scatterplot(data=sales_data, x="advertising", y="sales", hue="product", size="units_sold",
                sizes=(20, 200), alpha=0.7, ax=axes[0, 0])
axes[0, 0].set(title="A. Advertising vs sales", xlabel="Advertising", ylabel="Sales")
axes[0, 0].legend(fontsize=8, loc="upper left")

# B. distribution of profit; dashed lines = mean and median
sns.histplot(data=sales_data, x="profit", bins=20, kde=True, ax=axes[0, 1])
axes[0, 1].axvline(sales_data["profit"].mean(), color="red", linestyle="--",
                   label=f"mean = {sales_data['profit'].mean():.0f}")
axes[0, 1].axvline(sales_data["profit"].median(), color="green", linestyle="--",
                   label=f"median = {sales_data['profit'].median():.0f}")
axes[0, 1].set(title="B. Distribution of profit", xlabel="Profit", ylabel="Number of days")
axes[0, 1].legend()

# C. profit by product
sns.boxplot(data=sales_data, x="product", y="profit", ax=axes[1, 0])
axes[1, 0].set(title="C. Profit by product", xlabel="Product", ylabel="Profit")

# D. correlations; vmin/vmax fixed so 0 is always white
sns.heatmap(correlation_matrix, annot=True, fmt=".2f", cmap="coolwarm", vmin=-1, vmax=1, ax=axes[1, 1])
axes[1, 1].set_title("D. Correlation matrix")

# Task 3: main title and spacing
fig.suptitle("Sales dashboard", fontsize=16)
fig.tight_layout()

fig.savefig(OUT / "exercise_4_dashboard.png", dpi=100)
plt.show()
