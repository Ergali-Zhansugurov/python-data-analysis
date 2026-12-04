import matplotlib.pyplot as plt

from energy_data import OUT, build_df_full

df_full = build_df_full()

daily_stats = df_full["consumption_kwh"].resample("D").agg(["mean", "max"])
six_hours = df_full["consumption_kwh"].resample("6h").mean()
print("Task 4) daily mean and max:\n", daily_stats)
print("\n6-hour mean:\n", six_hours.head(8))

fig, axes = plt.subplots(1, 2, figsize=(13, 4))
daily_stats.plot(ax=axes[0], marker="o", title="Daily consumption: mean and max")
axes[0].set_xlabel("Day")
axes[0].set_ylabel("kWh")
six_hours.plot(ax=axes[1], marker="o", title="Mean consumption per 6 hours")
axes[1].set_xlabel("Time")
axes[1].set_ylabel("kWh")
fig.tight_layout()
fig.savefig(OUT / "task_4_resample.png", dpi=100)
plt.show()
