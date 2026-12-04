import matplotlib.pyplot as plt
import pandas as pd

from energy_data import OUT, build_df_full

df_full = build_df_full()

# Task 7. rolling: equal weights 1/3 for the last 3 values (first 2 rows NaN)
#         ewm(span=3): weight of the newest value alpha = 2 / (3 + 1) = 0.5, older values fade out
#         -> after a sudden jump the exponential mean reacts faster
rolling_mean = df_full["consumption_kwh"].rolling(window=3).mean()
ewm_mean = df_full["consumption_kwh"].ewm(span=3).mean()
compare = pd.DataFrame({"consumption": df_full["consumption_kwh"], "rolling_3": rolling_mean, "ewm_span3": ewm_mean})
print("Task 7)\n", compare.head(8).round(2))
ax = compare.plot(figsize=(12, 4), style=["-o", "--", "-"], title="Rolling mean (3) and exponential mean (span=3)")
ax.set_xlabel("Time")
ax.set_ylabel("kWh")
ax.figure.savefig(OUT / "task_7_windows.png", dpi=100)

# Task 8. one row per day
by_day = df_full.groupby(df_full.index.normalize())
summary = pd.DataFrame({
    "total_kwh": by_day["consumption_kwh"].sum(),
    "avg_change_kwh": by_day["change_kwh"].mean(),
})
summary["first_timestamp"] = (df_full.index.to_series()
                              .groupby(df_full.index.normalize()).min()
                              .dt.tz_localize("Asia/Almaty"))
summary["period"] = summary.index.to_period("D")
summary.index.name = "day"
print("\nTask 8)\n", summary)
plt.show()
