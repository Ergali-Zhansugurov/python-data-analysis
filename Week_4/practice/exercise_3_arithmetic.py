import numpy as np

from exercise_1_create_arrays import ones, myarray1, myarray2

# myarray1 has shape (3, 3), myarray2 has shape (3, 5).
# Element-wise operations need equal (or broadcastable) shapes, so they fail:
try:
    myarray1 + myarray2
except ValueError as error:
    print("myarray1 + myarray2 ->", error)

# For b), c), d), f) we take the first 3 columns of myarray2 -> shape (3, 3)
part2 = myarray2[:, :3]
print("myarray2[:, :3]:\n", part2)

# a) divide ones by 3
print("\na)\n", ones / 3)

# b) add
print("\nb)\n", myarray1 + part2)

# c) subtract myarray1 from myarray2, store in a new array
difference = part2 - myarray1
print("\nc)\n", difference)

# d) element-wise multiplication
print("\nd)\n", myarray1 * part2)

# e) matrix multiplication works on the full arrays: (3, 3) @ (3, 5) -> (3, 5)
myarray3 = myarray1 @ myarray2
print("\ne) myarray3:\n", myarray3)

# f) divide myarray1 by myarray2
print("\nf)\n", myarray1 / part2)

# g) cube of myarray1, divided by 2
print("\ng)\n", myarray1 ** 3 / 2)

# h) square root of myarray2, divided by 2, rounded to 2 decimals
print("\nh)\n", np.round(np.sqrt(myarray2) / 2, 2))
