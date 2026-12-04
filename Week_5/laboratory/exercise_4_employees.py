import numpy as np
import pandas as pd

data = {
    "Name": ["Alice", "Bob", "Charlie", "Alice", "Eve", "Frank", "Grace", "Bob", "Hannah", "Ian"],
    "Department": ["HR", "Finance", "IT", "HR", "Finance", "IT", "Finance", "HR", "IT", "Finance"],
    "Salary": [50000, 60000, 70000, 52000, 62000, 68000, 61000, 59000, 72000, 60000],
    "Bonus": [5000, 7000, 6000, 5200, 6500, np.nan, 6100, 5800, 7100, 6900],
    "Joining_Year": [2015, 2016, 2017, 2015, 2018, 2017, 2016, 2016, 2015, 2018]
}
df = pd.DataFrame(data)
print(df)

# 1) unique departments
print("\n1)", df["Department"].unique().tolist())

# 2) how many times each name appears
print("\n2)\n", df["Name"].value_counts())

# 3) `"Alice" in df["Name"]` would check the INDEX (0..9), not the values!
for name in ["Alice", "David"]:
    print("\n3)", name, "present:", name in df["Name"].values)

# 4) mean, median, standard deviation
print("\n4) mean:", df["Salary"].mean(), " median:", df["Salary"].median(),
      " std:", round(df["Salary"].std(), 2))

# 5) statistics for numeric columns
print("\n5)\n", df.describe())

# 6) max salary in each department
print("\n6)\n", df.groupby("Department")["Salary"].max())

# 7) all rows for Alice (boolean mask)
print("\n7)\n", df[df["Name"] == "Alice"])

# 8) average salary per person
print("\n8)\n", df.groupby("Name")["Salary"].mean())

# 9) with Name as index, the index is not unique:
#    loc returns a DataFrame for a repeated label and a single row (Series) for a unique one
by_name = df.set_index("Name")
print("\n9) index is unique:", by_name.index.is_unique)
print("loc['Alice'] ->", type(by_name.loc["Alice"]).__name__, "\n", by_name.loc["Alice"])
print("loc['Eve']   ->", type(by_name.loc["Eve"]).__name__)

# 10) salary descending
print("\n10)\n", df.sort_values("Salary", ascending=False))

# 11) by Department, inside a department by Joining_Year
print("\n11)\n", df.sort_values(["Department", "Joining_Year"]))

# 12) highest bonus -> rank 1; the missing bonus gets no rank (NaN)
df["Bonus_Rank"] = df["Bonus"].rank(ascending=False)
print("\n12)\n", df[["Name", "Bonus", "Bonus_Rank"]].sort_values("Bonus_Rank"))

# 13) apply: call the function for every value
df["Salary_in_Thousands"] = df["Salary"].apply(lambda s: s / 1000)
print("\n13)\n", df[["Name", "Salary", "Salary_in_Thousands"]])

# 14) map: replace every value using the dictionary (new column keeps the original)
df["Dept_Abbr"] = df["Department"].map({"Finance": "FIN", "HR": "HR", "IT": "IT"})
print("\n14)\n", df[["Name", "Department", "Dept_Abbr"]])

# 15) apply with lambda and if/else
df["Level"] = df["Joining_Year"].apply(lambda y: "Senior" if y <= 2016 else "Junior")
print("\n15)\n", df[["Name", "Joining_Year", "Level"]])

# 16) Series of averages (index = department), then map it to every employee
dept_avg = df.groupby("Department")["Salary"].mean()
print("\n16) average per department:\n", dept_avg)
df["Diff_From_Dept_Avg"] = df["Salary"] - df["Department"].map(dept_avg)
print(df[["Name", "Department", "Salary", "Diff_From_Dept_Avg"]])

# 17) Series + Series is matched by index LABELS
allowance = pd.Series(range(1000, 11000, 1000))         # index 0..9
print("\n17) Bonus + allowance (Series):\n", df["Bonus"] + allowance)
print("\nBonus + 1000 (broadcasting a number to every row):\n", df["Bonus"] + 1000)
# The difference shows when the order of rows changes:
shuffled = df.sort_values("Salary")
by_label = shuffled["Bonus"] + allowance                # each row gets ITS allowance
by_position = shuffled["Bonus"] + allowance.values      # numpy array: just by position
print("\nafter sorting, by label vs by position:\n",
      pd.DataFrame({"by_label": by_label, "by_position": by_position}))

# 18) NaN + number = NaN, so fill_value=0 treats the missing bonus as 0
df["Total_Pay"] = df["Salary"].add(df["Bonus"], fill_value=0)
print("\n18)\n", df[["Name", "Salary", "Bonus", "Total_Pay"]])

# 19) factor per department -> per employee with map, then mul
factor = pd.Series([1.05, 1.1, 1.0], index=["HR", "Finance", "IT"])
df["New_Salary"] = df["Salary"].mul(df["Department"].map(factor), fill_value=1)
print("\n19)\n", df[["Name", "Department", "Salary", "New_Salary"]])
# fill_value matters when a factor is missing: here IT has no factor -> salary stays the same
factor_no_it = pd.Series([1.05, 1.1], index=["HR", "Finance"])
print("\nwithout IT factor:\n",
      df["Salary"].mul(df["Department"].map(factor_no_it), fill_value=1))
