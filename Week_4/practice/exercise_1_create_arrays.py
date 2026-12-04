import numpy as np

# a) 1-D array of 10 zeros
zeros = np.zeros(10)

# b) 1-D array of vowels
vowels = np.array(['a', 'e', 'i', 'o', 'u'])

# c) 2-D array of ones: 2 rows, 5 columns, dtype int
ones = np.ones((2, 5), dtype=int)

# d) 2-D array from nested lists: 3 rows, 3 columns
myarray1 = np.array([[2.7, -2, -19],
                     [0, 3.4, 99.9],
                     [10.6, 0, 13]])

# e) arange: start 4, step 4, 15 elements (3 * 5) -> 4, 8, ..., 60
myarray2 = np.arange(4, 64, 4, dtype=float).reshape(3, 5)


if __name__ == "__main__":
    print("zeros:\n", zeros)
    print("vowels:\n", vowels)
    print("ones:\n", ones)
    print("myarray1:\n", myarray1)
    print("myarray2:\n", myarray2)
