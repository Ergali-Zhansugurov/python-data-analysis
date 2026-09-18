"""
Exercise 2:
Create a 2D array of zero integers, fill it with some numbers, print out
the full array, then print out some slices from the array.
"""

import numpy as np
import random

ROWS = 4
COLS = 5

print(f"Creating a {ROWS}x{COLS} array of zeros...")

array_2d = np.zeros((ROWS, COLS), dtype=int)

print("Initial array:" + "\n" + str(array_2d))

for i in range(array_2d.shape[0]):
    for j in range(array_2d.shape[1]):
        array_2d[i][j] = random.randint(1, 10)

print("Filled array:" + "\n" + str(array_2d))

print("First row:", array_2d[0])
print("First column:", array_2d[:, 0])
print("Top-left 2x2 block:" + "\n" + str(array_2d[:2, :2]))

