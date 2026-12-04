import numpy as np

x = np.array([1, 2, 1, 1, 3, 4, 3, 1, 1, 2, 1, 1, 2])

# indices of all ones: [0 2 3 7 8 10 11]
ones_positions = np.where(x == 1)[0]
print("positions of 1:", ones_positions)

# 5th repetition -> index 4 (counting from 0)
print("index of 5th repetition of 1:", ones_positions[4])
