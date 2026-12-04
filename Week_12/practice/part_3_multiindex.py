from coffee_data import build_full

full = build_full()

# 3.1 two keys -> two index levels
by_city_drink = full.groupby(["city", "drink"], observed=True)["amount"].sum()
astana = by_city_drink.loc["Astana"]                    # the outer level
astana_latte = by_city_drink.loc[("Astana", "latte")]  # both levels -> one number
print("3.1)", by_city_drink.index.names, "\n", astana, "\nastana_latte:", astana_latte)

# 3.2 move levels around
wide = by_city_drink.unstack()                          # inner level (drink) -> columns
swapped = by_city_drink.swaplevel().sort_index()        # drink becomes the outer level
latte_all = swapped.loc["latte"]
long_again = wide.stack()                               # columns -> inner index level
print("\n3.2) wide:\n", wide, "\n\nlatte_all:\n", latte_all)
print("long_again equals by_city_drink:", long_again.equals(by_city_drink))
