import pandas as pd

from exercise_1_create_series import Vowels

# a) set all values to 10
Vowels[:] = 10
print("a)\n", Vowels)

# b) divide all values by 2 (Vowels itself does not change)
print("\nb)\n", Vowels / 2)

# c) same labels, values 2, 5, 6, 3, 8
Vowels1 = pd.Series([2, 5, 6, 3, 8], index=['a', 'e', 'i', 'o', 'u'])
print("\nc)\n", Vowels1)

# d) addition is done by matching labels: 'a' + 'a', 'e' + 'e', ...
Vowels3 = Vowels + Vowels1
print("\nd) Vowels3:\n", Vowels3)

# e) subtract, multiply, divide
print("\ne) Vowels - Vowels1:\n", Vowels - Vowels1)
print("\nVowels * Vowels1:\n", Vowels * Vowels1)
print("\nVowels / Vowels1:\n", Vowels / Vowels1)

# f) new labels
Vowels1.index = ['A', 'E', 'I', 'O', 'U']
print("\nf)\n", Vowels1)
