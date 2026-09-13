"""
Exercise 3 (Lists):
Create a list with the names of 10 'friends'.
Create a second matching list with their years of birth.
"""

CURRENT_YEAR = 2026

names = [
    "dima", "nuric", "altunay", "denchik", "adal", "sultan", "nursultan", "dastan", "azamat", "nurbolat"
]
years = [
    "2007", "2007", "2006", "2008", "2005", "2009", "2004", "2010", "2003", "2002"
]

for i in range(len(names)):

    age = CURRENT_YEAR - int(years[i])

    print(f"{names[i]} is {age} years old.")

sum = 0

for i in range(len(years)):

    sum += int(years[i])

average_year = sum / len(years)
print(f"Average year of birth: {average_year}")



