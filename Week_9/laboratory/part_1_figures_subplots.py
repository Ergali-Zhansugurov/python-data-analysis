import matplotlib.pyplot as plt

from lab_data import OUT, noise, walk, xs, ys

# 1.1 one Figure with a 2x2 grid of Axes; sharex=True -> all panels use the same x range
fig, axes = plt.subplots(2, 2, sharex=True, figsize=(8, 6))

# 1.2 top left. Format string "ko--": k = black, o = circle markers, -- = dashed line
#     same with keywords: axes[0, 0].plot(walk, color="k", marker="o", linestyle="--")
axes[0, 0].plot(walk, "ko--")
axes[0, 0].set_title("1.2  walk, 'ko--'")

# 1.3 top right. Two lines + legend; "steps-post" = the value holds until the next point (a staircase)
axes[0, 1].plot(walk, "k--", label="Default")
axes[0, 1].plot(walk, "k-", drawstyle="steps-post", label="steps-post")
axes[0, 1].legend(loc="best")     # the legend shows the label= of every line
axes[0, 1].set_title("1.3  drawstyle + legend")

# 1.4 bottom right. Histogram: 100 values of noise counted in 20 bins, alpha=0.3 = 70 percent transparent
axes[1, 1].hist(noise, bins=20, color="k", alpha=0.3)
axes[1, 1].set_title("1.4  hist(noise, bins=20)")

# 1.5 bottom left. Scatter = points without lines
axes[1, 0].scatter(xs, ys)
axes[1, 0].set_title("1.5  scatter(xs, ys)")

# spacing is a FIGURE method: wspace = gap between columns, hspace = gap between rows
fig.subplots_adjust(wspace=0.3, hspace=0.4)

fig.savefig(OUT / "part_1.png", dpi=100)
plt.show()        # opens a window; the script continues after you close it
