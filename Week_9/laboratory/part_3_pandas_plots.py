import matplotlib.pyplot as plt
import pandas as pd

from lab_data import OUT, monthly, tips

# 3.1 drop the data entry error: a tip of 100 percent of the bill or more
clean = tips[tips["tip_pct"] < 1].copy()
print("3.1) rows:", len(tips), "->", len(clean), "| max tip_pct:", round(clean["tip_pct"].max(), 3))

# 3.2 DataFrame.plot: one line per column, index (months) on x, legend automatic. Returns the Axes.
ax_line = monthly.plot(figsize=(8, 4), title="Revenue by region")
ax_line.figure.savefig(OUT / "part_3_2_line.png", dpi=100)

# 3.3 subplots=True: one panel per column. Returns an ARRAY of 3 Axes.
axes_sub = monthly.plot(subplots=True, sharex=True, figsize=(8, 6))
axes_sub[0].figure.savefig(OUT / "part_3_3_subplots.png", dpi=100)

# 3.4 mean tip_pct per (day, smoker): groupby gives a Series with a 2-level index,
#     unstack moves the inner level (smoker) to the columns -> table 4 days x 2
avg = (clean.groupby(["day", "smoker"])["tip_pct"].mean().unstack()
       .reindex(["Thur", "Fri", "Sat", "Sun"]))          # calendar order instead of alphabetical
print("\n3.4) avg:\n", avg.round(3))
ax_bar = avg.plot.bar(rot=0)          # one group per row (day), one bar per column (No / Yes)
ax_bar.figure.savefig(OUT / "part_3_4_bar.png", dpi=100)

# 3.5 counts of party size per day -> shares (each row / its row total), so days of different size compare
ct = pd.crosstab(clean["day"], clean["size"])
shares = ct.div(ct.sum(axis=1), axis=0)
print("\n3.5) ct:\n", ct, "\n\nshares (each row sums to 1):\n", shares.round(2))
ax_share = shares.plot.barh(stacked=True)
ax_share.figure.savefig(OUT / "part_3_5_shares.png", dpi=100)

# 3.6 pandas plots into axes we made ourselves (ax=...); density = smoothed histogram (needs scipy)
fig_h, axes_h = plt.subplots(1, 2, figsize=(10, 4))
clean["tip_pct"].plot.hist(bins=30, ax=axes_h[0], title="hist, bins=30")
clean["tip_pct"].plot.density(ax=axes_h[1], title="density")
fig_h.savefig(OUT / "part_3_6_hist_density.png", dpi=100)

plt.show()      # opens all 5 figures
