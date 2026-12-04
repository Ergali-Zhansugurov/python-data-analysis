import pandas as pd

from lab_data import load_autos

autos = load_autos()
print("shape:", autos.shape)
print("makers:", sorted(autos["make"].unique()))

# 10.1
makers1 = ["toyota", "nissan", "mazda", "honda", "mitsubishi", "subaru", "volkswagen", "volvo"]
df1 = autos[autos["make"].isin(makers1)]
print("\n10.1) body styles per maker:\n", pd.crosstab(df1["make"], df1["body_style"], margins=True))
# crosstab with values + aggfunc = the same as pivot_table; NaN = the maker has no such body style
print("\naverage curb weight:\n",
      pd.crosstab(df1["make"], df1["body_style"], values=df1["curb_weight"], aggfunc="mean").round(1))

# 10.2
makers2 = ["chevrolet", "audi", "mercedes", "honda", "plymouth", "subaru", "volkswagen", "volvo"]
df2 = autos[autos["make"].isin(makers2)]
print("\n10.2) body styles per maker:\n", pd.crosstab(df2["make"], df2["body_style"]))
# a LIST as the 2nd argument -> two column levels: body_style, then drive_wheels
print("\nbody style x drive wheels:\n", pd.crosstab(df2["make"], [df2["body_style"], df2["drive_wheels"]]))

# 10.3
makers3 = ["nissan", "audi", "mercedes", "bmw", "dodge", "saab", "alfa-romero", "isuzu"]
df3 = autos[autos["make"].isin(makers3)]
print("\n10.3) body styles per maker:\n", pd.crosstab(df3["make"], df3["body_style"]))
print("\nminimal length:\n", pd.crosstab(df3["make"], df3["body_style"], values=df3["length"], aggfunc="min"))
