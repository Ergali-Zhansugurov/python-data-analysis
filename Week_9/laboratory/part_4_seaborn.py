import matplotlib.pyplot as plt
import seaborn as sns

from lab_data import OUT, tips

clean = tips[tips["tip_pct"] < 1].copy()        # same as task 3.1
DAYS = ["Thur", "Fri", "Sat", "Sun"]

fig, axes = plt.subplots(2, 2, figsize=(12, 9))

# 4.1 bar = MEAN tip_pct per day, black line = 95 percent confidence interval; hue splits by Lunch / Dinner
ax_sns = sns.barplot(data=clean, x="day", y="tip_pct", hue="time", order=DAYS, ax=axes[0, 0])

# 4.2 scatter + fitted regression line + light band = confidence interval of the line
ax_reg = sns.regplot(data=clean, x="total_bill", y="tip", ax=axes[0, 1])
ax_reg.set_title("Tip versus bill")

# 4.3 numbers on x, categories on y -> horizontal boxes
#     box = middle 50 percent (Q1..Q3), line = median, whiskers = up to 1.5 * IQR, dots = outliers
ax_box = sns.boxplot(data=clean, x="tip_pct", y="day", order=DAYS, ax=axes[1, 0])

# 4.4 correlation r from -1 to 1; vmin/vmax fix the colour scale so 0 is always white
corr = clean[["total_bill", "tip", "size", "tip_pct"]].corr()
print("4.4) corr:\n", corr.round(2))
ax_heat = sns.heatmap(corr, annot=True, cmap="coolwarm", vmin=-1, vmax=1, ax=axes[1, 1])

fig.tight_layout()
fig.savefig(OUT / "part_4_seaborn.png", dpi=100)
plt.show()
