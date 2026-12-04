import string

import numpy as np
import pandas as pd

# a) 26 letters, default index 0..25
EngAlph = pd.Series(list(string.ascii_lowercase))

# b) 5 zeros with labels a, e, i, o, u
Vowels = pd.Series(0, index=['a', 'e', 'i', 'o', 'u'])

# c) from a dictionary: keys (names) become the index, values (roll numbers) the data
Friends = pd.Series({'Aidar': 101, 'Dana': 102, 'Erlan': 103,
                     'Madina': 104, 'Timur': 105})

# d) empty Series
MTseries = pd.Series()

# e) days in each month, labels 1..12
MonthDays = pd.Series(np.array([31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]),
                      index=np.arange(1, 13))


if __name__ == "__main__":
    print("EngAlph:\n", EngAlph)
    print("\nVowels:\n", Vowels)
    print("Vowels is empty:", Vowels.empty)
    print("\nFriends:\n", Friends)
    print("\nMTseries:\n", MTseries)
    print("MTseries is empty:", MTseries.empty)
    print("\nMonthDays:\n", MonthDays)
