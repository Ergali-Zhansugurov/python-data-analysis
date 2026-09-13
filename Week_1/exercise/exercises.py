"""
Laboratory Work №1 — Exercises
List / Set / Dict comprehensions and generator expressions.

Run:  python exercises.py
"""


def exercise_1():
    """Exercise 1: Squares of Numbers
    Use a list comprehension to create a list of squares.
    Tip: new_list = [expression for item in iterable]
    """
    numbers = [1, 2, 3, 4, 5]
    squares = [x ** 2 for x in numbers]
    print(squares)


def exercise_2():
    """Exercise 2: Even Numbers
    Create a list containing only even numbers using list comprehension.
    Tip: add a filter -> [expression for item in iterable if condition]
         a number is even when  x % 2 == 0
    """
    numbers = list(range(1, 21))
    even_numbers = [x for x in numbers if x % 2 == 0]
    print(even_numbers)


def exercise_3():
    """Exercise 3: Convert Strings to Uppercase
    Create a new list where every word is uppercase.
    Tip: strings have an .upper() method.
    """
    words = ["python", "java", "c++", "javascript"]
    uppercase_words = []
    for word in words:
        uppercase_words.append(word.upper())
    print(uppercase_words)


def exercise_4():
    """Exercise 4: Word Lengths
    Create a list containing the length of each word.
    Tip: len(word) gives the length.
    """
    words = ["apple", "banana", "grape", "kiwi"]
    word_lengths = [len(word) for word in words]
    print(word_lengths)


def exercise_5():
    """Exercise 5: Create a Dictionary
    Create a dictionary where each student has an initial score of 0.
    Tip: new_dict = {key_expr: value_expr for item in iterable}
    """
    students = ["Alice", "Bob", "Charlie", "David"]
    student_scores = {student: 0 for student in students}
    print(student_scores)


def exercise_6():
    """Exercise 6: Unique Characters
    Create a set containing all unique letters.
    Tip: new_set = {expression for item in iterable}
         iterating over a string yields its characters.
    """
    text = "programming"
    unique_characters = {char for char in text}
    print(unique_characters)


def exercise_7():
    """Exercise 7: Flatten a Nested List
    Use a nested list comprehension to create a single flat list.
    Tip: [item for sublist in matrix for item in sublist]
         the loops read left to right, like two nested for-loops.
    """
    matrix = [
        [1, 2, 3],
        [4, 5],
        [6, 7, 8],
    ]
    flat_list = [item for sublist in matrix for item in sublist]
    print(flat_list)


def exercise_8():
    """Exercise 8: Create Multiplication Table
    Create a list containing the multiplication table of 5 (5*1 ... 5*10).
    Tip: iterate i over range(1, 11) and multiply.
         For the "5 x 1 = 5" lines use an f-string in a normal for-loop.
    """
    n = 5
    multiplication_table = [f"{n} x {i} = {n * i}" for i in range(1, 11)]
    print(multiplication_table)


if __name__ == "__main__":
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    exercise_5()
    exercise_6()
    exercise_7()
    exercise_8()
