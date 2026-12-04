import matplotlib.pyplot as plt
import pandas as pd

from lab_data import OUT, build_full

full = build_full()

# 2.1 horizontal bars sorted ascending -> the largest bar is on top; values at the end of the bars
by_drink = full.groupby("drink")["amount"].sum().sort_values()
fig1, ax1 = plt.subplots(figsize=(8, 4))
by_drink.plot.barh(ax=ax1, color="tab:brown")
ax1.bar_label(ax1.containers[0], fmt="{:,.0f}", padding=3)
ax1.set_title("Revenue by drink, 12 weeks")
ax1.set_xlabel("Revenue, tenge")
ax1.set_ylabel("Drink")
ax1.set_xlim(0, by_drink.max() * 1.15)            # room for the labels
fig1.savefig(OUT / "part_2_1_bar.png", dpi=100)

# 2.2 daily revenue per city: groupby city -> resample by day inside every city -> cities to columns
daily_city = (full.set_index("order_time")
                  .groupby("city")["amount"]
                  .resample("D").sum()
                  .unstack("city"))
ax2 = daily_city.plot(figsize=(12, 4), linewidth=1)
ax2.set_title("Daily revenue by city")
ax2.set_xlabel("Date")
ax2.set_ylabel("Revenue, tenge")
ax2.legend(title="City")
ax2.figure.savefig(OUT / "part_2_2_lines.png", dpi=100)

# 2.3 median (2500) > mean (~2278): more than half of the orders have 2-3 drinks,
#     the mean is pulled down by cheap one-drink orders; no long tail of expensive orders (max 4350)
mean_amount = full["amount"].mean()
median_amount = full["amount"].median()
fig3, ax3 = plt.subplots(figsize=(8, 4))
ax3.hist(full["amount"], bins=20, color="tab:gray", edgecolor="white")
ax3.axvline(mean_amount, color="tab:red", linestyle="--", label=f"mean = {mean_amount:,.0f}")
ax3.axvline(median_amount, color="tab:blue", linestyle="--", label=f"median = {median_amount:,.0f}")
ax3.set_title("Distribution of the order amount")
ax3.set_xlabel("Amount, tenge")
ax3.set_ylabel("Number of orders")
ax3.legend()
fig3.savefig(OUT / "part_2_3_hist.png", dpi=100)
print(f"2.3) mean: {mean_amount:.1f} | median: {median_amount:.1f}")

# 2.4 stacked shares of payment per city + box plot of amount per size (in the order S, M, L)
fig4, axes = plt.subplots(1, 2, figsize=(13, 4))
pay_share = pd.crosstab(full["city"], full["payment"], normalize="index")     # every row sums to 1
pay_share.plot.bar(stacked=True, ax=axes[0], rot=0)
axes[0].set_title("Payment methods by city (share)")
axes[0].set_xlabel("City")
axes[0].set_ylabel("Share of orders")
axes[0].legend(title="Payment", loc="lower right")
sizes = ["S", "M", "L"]           # df.boxplot(by=...) would sort the labels as text: L, M, S
axes[1].boxplot([full.loc[full["size"] == s, "amount"] for s in sizes], tick_labels=sizes)
axes[1].set_title("Order amount by size")
axes[1].set_xlabel("Size")
axes[1].set_ylabel("Amount, tenge")
fig4.suptitle("Coffee chain: payments and sizes")
fig4.tight_layout()
fig4.savefig(OUT / "lab12_plots.png", dpi=150)
print("\n2.4) payment shares:\n", pay_share.round(3))
print("\nsaved to", OUT)
plt.show()
