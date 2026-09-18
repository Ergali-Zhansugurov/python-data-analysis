"""
Exercises (NumPy arrays):

1. Build an array of size N that consists of N odd numbers.
2. Given N, first term A and common difference D of an ARITHMETIC progression,
   output the first N terms.
3. Given N, first term A and ratio D of a GEOMETRIC progression,
   output the first N terms.
4. Given N, output an array with the first N Fibonacci numbers.
5. Given N (> 2), A and B: output an array of size N where element[0] = A,
   element[1] = B, and every next element = sum of ALL previous elements.
"""

import numpy as np

N = 10        
A = 2         
D = 3         
B = 5         

def odd_numbers_array(n):
    return 2 * np.arange(n) + 1

print("1. Array of odd numbers:", odd_numbers_array(N))

def arithmetic_progression():
    return A + np.arange(N) * D

print("2. Arithmetic progression:", arithmetic_progression())

def geometric_progression():
    return A * (D ** np.arange(N))

print("3. Geometric progression:", geometric_progression())

def fibonacci_numbers():
    array = np.zeros(N, dtype=int)
    array[1] = 1
    for i in range(2, N):
        array[i] = array[i - 1] + array[i - 2]
    return array

print("4. Fibonacci numbers:", fibonacci_numbers())

def sum_of_previous_elements():
    array = np.zeros(N, dtype=int)
    array[0] = A
    array[1] = B
    for i in range(2, N):
        array[i] = array[:i].sum()
    return array

print("5. Sum of previous elements:", sum_of_previous_elements())

