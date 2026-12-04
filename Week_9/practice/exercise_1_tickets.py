"""Exercise 1: tickets sold per day, line plot, day numbers replaced by day names, magenta line."""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

OUT = Path(__file__).parent / "output"
OUT.mkdir(exist_ok=True)

tickets = pd.DataFrame({
    "Day": [1, 2, 3, 4, 5, 6, 7],
    "Tickets sold": [2000, 2800, 3000, 2500, 2300, 2500, 1000],
})

fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(tickets["Day"], tickets["Tickets sold"], color="magenta", marker="o")

# show names instead of 1..7: first the positions, then the texts
ax.set_xticks(tickets["Day"])
ax.set_xticklabels(["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"])

ax.set(title="Tickets sold during the week", xlabel="Day", ylabel="Tickets sold")
ax.grid(True)

fig.savefig(OUT / "exercise_1_tickets.png", dpi=100, bbox_inches="tight")
plt.show()
