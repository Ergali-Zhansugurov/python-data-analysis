import numpy as np

# 14 rows * 3 columns = 42 elements: -1, -0.75, ..., 9.25
myarray4 = np.arange(-1, -1 + 42 * 0.25, 0.25).reshape(14, 3)
print("myarray4:\n", myarray4)

# 14 rows can't be split into 3 equal parts: np.split raises an error
try:
    np.split(myarray4, 3)
except ValueError as error:
    print("\nnp.split ->", error)

# np.array_split allows unequal parts: 5 + 5 + 4 rows
for i, part in enumerate(np.array_split(myarray4, 3), start=1):
    print(f"\npart {i}, shape {part.shape}:\n", part)

# a) sum of all elements
print("\na)", myarray4.sum())

# b) sum row wise (along each row -> axis=1)
print("\nb)", myarray4.sum(axis=1))

# c) sum column wise (along each column -> axis=0)
print("\nc)", myarray4.sum(axis=0))

# d) max of all elements
print("\nd)", myarray4.max())

# e) min in each row
print("\ne)", myarray4.min(axis=1))

# f) mean in each row
print("\nf)", myarray4.mean(axis=1))

# g) standard deviation column wise
print("\ng)", myarray4.std(axis=0))
