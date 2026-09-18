"""
Laboratory Work 2 — Option 1
A list of numbers is given.
1. Find the number of positive (>0) items in the list.
2. Print the value of the largest item, then the index of its first
   occurrence.
3. Print the value of the smallest odd element, or 0 if there are none.
"""

numbers = [3, -7, 12, 8, -2, 12, 5, 0, -9, 7]

positive_count = sum(1 for n in numbers if n > 0)
print(f"Positive numbers: {positive_count}")

largest = max(numbers)
largest_index = numbers.index(largest)
print(f"Largest value: {largest}, index: {largest_index}")

odd_numbers = [n for n in numbers if n % 2 != 0]
smallest_odd = min(odd_numbers) if odd_numbers else 0
print(f"Smallest odd value: {smallest_odd}")
