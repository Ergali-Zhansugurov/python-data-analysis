from lab_data import load_holidays

holidays = load_holidays()

# pivot table: two index levels (travel method, resort), mean price
pt_hol = holidays.pivot_table(index=["Travel Method", "Resort Name"], values="Price", aggfunc="mean")
print("pivot table:\n", pt_hol)

plane = pt_hol.loc["Plane"]          # the "filter" Travel Method = Plane: select the outer level

# 8.1 resorts starting with S (Seville, Santiago)
print("\n8.1) Plane + S:\n", plane[plane.index.str.startswith("S")])

# 8.2 resorts starting with B (Barcelona, Berlin): Berlin is reached only by Coach -> only Barcelona
print("\n8.2) Plane + B:\n", plane[plane.index.str.startswith("B")])

# 8.3 Paris and Malaga: Paris (Euro Disney) is reached only by Train -> only Malaga
print("\n8.3) Plane + Paris/Malaga:\n", plane[plane.index.str.contains("Paris|Malaga")])

# proof: Berlin and Paris exist, but with another travel method
names = pt_hol.index.get_level_values("Resort Name")
print("\nwithout the Plane filter:\n", pt_hol[names.str.contains("Berlin|Paris|Barcelona|Malaga")])
