"""
Laboratory Work 2 — Option 2
A list of numbers is given.
1. Print all items that are larger than the previous item.
2. Determine how many elements are greater than both of their neighbors
   and output that count.
3. Print the smallest of all positive elements (at least one positive
   element is guaranteed to exist).
"""

numbers = [3, -7, 12, 8, -2, 15, 5, 0, -9, 7]

larger_than_previous = [numbers[i] for i in range(1, len(numbers)) if numbers[i] > numbers[i - 1]]
print(f"Items larger than the previous one: {larger_than_previous}")

greater_than_neighbors = sum(
    1
    for i in range(1, len(numbers) - 1)
    if numbers[i] > numbers[i - 1] and numbers[i] > numbers[i + 1]
)
print(f"Elements greater than both neighbors: {greater_than_neighbors}")

positive_numbers = [n for n in numbers if n > 0]
print(f"Smallest positive value: {min(positive_numbers)}")
