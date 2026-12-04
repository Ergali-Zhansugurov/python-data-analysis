from exercise_1_create_series import EngAlph, Vowels, Friends, MTseries, MonthDays

# a) dimensions, size and values
series = {"EngAlph": EngAlph, "Vowels": Vowels, "Friends": Friends,
          "MTseries": MTseries, "MonthDays": MonthDays}
for name, s in series.items():
    print(f"{name:9} ndim={s.ndim} size={s.size} values={s.values.tolist()}")

# b) a Series has its own name attribute
MTseries.name = 'SeriesEmpty'
print("\nb)", MTseries.name)

# c) name of the index
MonthDays.index.name = 'monthno'
Friends.index.name = 'Fname'
print("\nc)\n", MonthDays, "\n\n", Friends)

# d) 3rd and 2nd value -> positions 2 and 1. iloc = by position
print("\nd)\n", Friends.iloc[[2, 1]])

# e) 'e' is at position 4, 'p' at position 15; slice end is excluded -> 4:16
print("\ne)\n", EngAlph.iloc[4:16])

# f) first 10 values
print("\nf)\n", EngAlph.head(10))

# g) last 10 values
print("\ng)\n", EngAlph.tail(10))

# h)
print("\nh)\n", MTseries)
