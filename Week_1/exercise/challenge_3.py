"""
Laboratory Work №1 — Challenge 3: Number Classification
Given numbers = range(-10, 11), use a list comprehension with a conditional
expression to map each number to:
    negative -> "Negative"
    zero     -> "Zero"
    positive -> "Positive"
"""

numbers = range(-10, 11)

result = ["Negative" if x < 0 else ("Zero" if x == 0 else "Positive") for x in numbers]

print(result)
