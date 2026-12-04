import matplotlib.pyplot as plt
import pandas as pd

from lab_data import OUT, kz

# 5.1 only regions (cities of national status and Baikonur are excluded) + growth in percent
regions = kz[kz["kind"] == "region"].copy()
regions["growth_pct"] = (regions["pop_2022"] / regions["pop_2009"] - 1) * 100

top5 = regions.nlargest(5, "pop_2022").set_index("region")["pop_2022"]
other = regions["pop_2022"].sum() - top5.sum()             # everybody who is not in the top 5
share = pd.concat([top5, pd.Series({"Other": other})])
print("5.1) regions:", len(regions), "\ntop5:\n", top5, "\n\nshare:\n", share)

# 5.2 the figure; barh draws the FIRST value at the bottom -> sort ascending so the largest is on top
dash, dax = plt.subplots(2, 2, figsize=(12, 9))
top5.sort_values().plot.barh(ax=dax[0, 0])
share.plot.pie(ax=dax[0, 1], autopct="%1.1f%%", startangle=90)   # autopct writes the percent on each slice

# 5.3 scatter + name of the most populated region with an arrow
big = regions.loc[regions["pop_2022"].idxmax()]            # idxmax = index label of the max row
dax[1, 0].scatter(regions["area_km2"], regions["pop_2022"])
dax[1, 0].annotate(big["region"], xy=(big["area_km2"], big["pop_2022"]),
                   xytext=(60, -30), textcoords="offset points",
                   arrowprops=dict(arrowstyle="->", color="black"))

# 5.4 growth of all 17 regions, sorted; negative bars = population decreased
regions.set_index("region")["growth_pct"].sort_values().plot.barh(ax=dax[1, 1])

# 5.5 every panel: own title; non-pie panels: x and y labels
dax[0, 0].set(title="Top 5 regions by population, 2022", xlabel="Population, 2022", ylabel="Region")
dax[0, 1].set(title="Share of the top 5 in the population of regions", ylabel="")
dax[1, 0].set(title="Area versus population", xlabel="Area, km2", ylabel="Population, 2022")
dax[1, 1].set(title="Population growth 2009 to 2022", xlabel="Growth 2009 to 2022, %", ylabel="Region")
dax[1, 1].axvline(0, color="k", linewidth=0.8)     # extra: a line at 0 separates growth from decline

# 5.6 title of the whole figure, no overlapping, 12 in * 150 dpi = 1800 px
dash.suptitle("Kazakhstan regions dashboard")
dash.tight_layout()
dash.savefig(OUT / "kz_dashboard.png", dpi=150)
plt.show()
