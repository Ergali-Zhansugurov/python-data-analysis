"""
Laboratory Work №1 — Challenge 1: Prime Numbers
Using list comprehension, generate all prime numbers from 2 to 100.
"""

primes = [i for i in range(2, 101) if all(i % k != 0 for k in range(2, i))]

print(primes)


print(primes)