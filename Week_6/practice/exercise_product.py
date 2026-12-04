import pandas as pd

# a) the table from the picture
df = pd.DataFrame({'Item': ['TV', 'TV', 'TV', 'AC'],
                   'Company': ['LG', 'VIDEOCON', 'LG', 'SONY'],
                   'Peso': [12000, 10000, 15000, 14000],
                   'USD': [700, 650, 800, 750]})
print("a)\n", df)

# b) new rows: loc with a new label (len(df) = next free number)
df.loc[len(df)] = ['TV', 'SONY', 18000, 950]
df.loc[len(df)] = ['AC', 'LG', 13000, 690]
df.loc[len(df)] = ['Fridge', 'SONY', 16000, 820]
print("\nb)\n", df)

# c) maximum price of LG TV
lg_tv = df[(df['Item'] == 'TV') & (df['Company'] == 'LG')]
print("\nc) LG TVs:\n", lg_tv)
print("max price:\n", lg_tv[['Peso', 'USD']].max())

# d) sum of all products 
print("\nd)\n", df[['Peso', 'USD']].sum())

# e) median of USD for Sony: 750, 820, 950 -> middle value 820
print("\ne)", df[df['Company'] == 'SONY']['USD'].median())
