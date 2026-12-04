from lab_data import load_coasters

coasters = load_coasters()

# "opened after 2000" = strictly > 2000 (rides of the year 2000 are not after 2000)
after_2000 = coasters[coasters["Opened"] > 2000]
pt_coast = after_2000.pivot_table(index="Type", columns="Design", values="Speed ( mph )", aggfunc="mean")
print("pivot table (opened after 2000):\n", pt_coast)

answer = pt_coast.loc["Steel", "Sit Down"]
n = len(after_2000.query("Type == 'Steel' and Design == 'Sit Down'"))
print(f"\nSteel + Sit Down + after 2000: {answer:.2f} mph ({n} rides)")
