"""
Laboratory Work 2 — Exercise 4: Student Performance Analyzer
Create a function analyze_students() that takes three lists: student names,
math scores, and Python scores. Use zip() to combine the data and
enumerate() to assign each student a number starting from 1. Return a
dictionary containing each student's name, scores, average score, and
performance status: Excellent (average >= 90), Good (average >= 75),
Needs Improvement (average < 75).
"""

students = ["Ali", "Bob", "Charlie", "Diana", "Ethan"]
math_scores = [78, 92, 65, 88, 92]
python_scores = [85, 89, 70, 91, 95]


def analyze_students(names, math, python):
    result = {}
    for number, (name, math_score, python_score) in enumerate(zip(names, math, python), start=1):
        average = (math_score + python_score) / 2
        if average >= 90:
            status = "Excellent"
        elif average >= 75:
            status = "Good"
        else:
            status = "Needs Improvement"
        result[number] = {
            "name": name,
            "math": math_score,
            "python": python_score,
            "average": average,
            "status": status,
        }
    return result


print(analyze_students(students, math_scores, python_scores))
