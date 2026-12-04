import matplotlib.pyplot as plt

from lab_data import OUT, monthly, months

# given: North revenue, x positions 0..11
fig_n, ax_n = plt.subplots(figsize=(6, 4))
ax_n.plot(range(12), monthly["North"], "k-o", label="North")

# 2.1 title, axis names, legend (ax.set(...) sets several properties at once)
ax_n.set(title="North region revenue", xlabel="Month", ylabel="Revenue, million KZT")
ax_n.legend()

# 2.2 first WHERE the ticks are (positions 0..11), then WHAT is written there (12 month names)
#     set_xticklabels without set_xticks would put the names on the old automatic ticks (0, 2, 4, ...)
ax_n.set_xticks(range(12))
ax_n.set_xticklabels(months, rotation=45)

# 2.3 position of the maximum (argmax) and the maximum itself
peak_idx = int(monthly["North"].to_numpy().argmax())
peak_val = monthly["North"].max()
print(f"peak: {months[peak_idx]} (position {peak_idx}) = {peak_val}")
# xy = the point the arrow points at, xytext = where the text sits
# textcoords="offset points": xytext is measured in points FROM xy (here 40 left, 30 down)
ax_n.annotate("Peak", xy=(peak_idx, peak_val), xytext=(-40, -30), textcoords="offset points",
              arrowprops=dict(facecolor="black", shrink=0.05))

# 2.4 dpi * inches = pixels: 6 in * 200 dpi = 1200 px wide; bbox_inches="tight" cuts the empty border
fig_n.savefig(OUT / "north_revenue.png", dpi=200, bbox_inches="tight")
plt.show()
