"""
Laboratory Work №1 — Challenge 2: Student Grades
Using dictionary comprehension, create a new dictionary containing only
students with grades 80 or higher.
"""

grades = {
    "Alice": 82,
    "Bob": 59,
    "Charlie": 91,
    "David": 74,
    "Emma": 98,
}


passed_students = {name: g for name, g in grades.items() if g >= 80}
print(passed_students)