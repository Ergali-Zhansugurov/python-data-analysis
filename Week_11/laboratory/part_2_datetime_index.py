from taxi_data import get_rides

# 2.1 dates as the index (get_rides = Task 1.4 + set_index("pickup").sort_index())
rides = get_rides()
first_pickup = rides.index.min()
last_pickup = rides.index.max()
print("2.1)", type(rides.index).__name__, "| first_pickup:", first_pickup, "| last_pickup:", last_pickup)

# 2.2 select by date strings (partial string indexing), no boolean masks
mar5 = rides.loc["2019-03-05"]                  # one day = every time of that day
n_mar5 = len(mar5)
week2 = rides.loc["2019-03-04":"2019-03-10"]    # label slices include BOTH ends (all of 10 March)
n_week2 = len(week2)
march = rides.loc["2019-03"]                    # the whole month
n_march = len(march)
print("\n2.2) n_mar5:", n_mar5, "| n_week2:", n_week2, "| n_march:", n_march, "| all rows:", len(rides))
print("     week2 from", week2.index.min(), "to", week2.index.max())

# 2.3 one index value for many rows
fares = rides["fare"].copy()
fares.index = fares.index.normalize()           # 2019-03-05 14:23 -> 2019-03-05 00:00
has_dups = not fares.index.is_unique
fare_by_day = fares.groupby(level=0).mean()     # one group per repeated date
print("\n2.3) has_dups:", has_dups)
print(fare_by_day.head())
