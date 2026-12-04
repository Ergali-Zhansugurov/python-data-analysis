from exercise_1_create_arrays import zeros, vowels, ones, myarray1, myarray2

# a) ndim, shape, size, dtype, itemsize of every array
arrays = {"zeros": zeros, "vowels": vowels, "ones": ones,
          "myarray1": myarray1, "myarray2": myarray2}
for name, arr in arrays.items():
    print(f"{name:9} ndim={arr.ndim} shape={arr.shape} size={arr.size} "
          f"dtype={arr.dtype} itemsize={arr.itemsize}")

# b) all 10 elements of ones in a single row
print("\nb) ones in one row:\n", ones.reshape(1, 10))

# c) 2nd and 3rd element of vowels (indices 1 and 2)
print("\nc)", vowels[1:3])

# d) all elements of the 2nd and 3rd row of myarray1
print("\nd)\n", myarray1[1:3])

# e) elements of the 1st and 2nd column of myarray1
print("\ne)\n", myarray1[:, 0:2])

# f) 1st column of the 2nd and 3rd row of myarray1
print("\nf)", myarray1[1:3, 0])

# g) vowels reversed
print("\ng)", vowels[::-1])
