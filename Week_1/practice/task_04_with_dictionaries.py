"""
Exercises (Dictionary):
1. Take exercise 1 (food items + costs) and rewrite it with a dictionary.
2. Take exercise 3 (10 friends + years of birth) and rewrite it with a dictionary.
"""

CURRENT_YEAR = 2026


birth_years = {}

prices = {}

food_items = ["Apple", "Banana", "Carrot", "Bread", "Milk", "Eggs"]
costs      = [0.50,    0.30,     0.20,     1.10,    0.90,   2.40]


names = [
    "dima", "nuric", "altunay", "denchik", "adal", "sultan", "nursultan", "dastan", "azamat", "nurbolat"
]
years = [
    "2007", "2007", "2006", "2008", "2005", "2009", "2004", "2010", "2003", "2002"
]

def make_dict_from_2_lists(keys, values):
    result_dict = {}
    for i in range(len(keys)):
        result_dict[keys[i]] = values[i]
    return result_dict

prices = make_dict_from_2_lists(food_items, costs)

print(prices)



birth_years = make_dict_from_2_lists(names, years)

print(birth_years)


