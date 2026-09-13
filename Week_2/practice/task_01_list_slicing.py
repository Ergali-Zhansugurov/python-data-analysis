"""
Exercise 1 (Lists — indices & slicing):
Given a list of values, print individual elements by index (including
negative indices), then print several slices, then modify the list using
slice assignment.
"""

A = [18]
values = [23, 7, A, 0.23, 91, 4, 12]

print("First:", values[0])
print("Last:", values[-1])
print("Second to last:", values[-2])

print("Slice from index 1 to 4:", values[1:4])
print("Every second element:", values[::2])

print("Reversed list:", values[::-1])

a = values[2:4]

a[0].append(99)

print("Modified list by not a slice assignment:", values)


values[2:4] = [100,101,102]

print("Modified list by slice assignment:", values)