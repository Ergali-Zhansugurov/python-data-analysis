"""
Laboratory Work 2 — Exercise 3: Sorted Insert
Take in numbers as input until "stop" is entered. Insert each number into
a list so that the list stays sorted in ascending order, using .insert()
to place it in the right spot. If the number is already in the list, do
not add it again. Do not use any built-in sorting function.
"""


def insert_sorted(numbers, value):
    if value in numbers:
        return
    for i in range(len(numbers)):
        if value < numbers[i]:
            numbers.insert(i, value)
            return
    numbers.append(value)


def main():
    numbers = []
    while True:
        value = input("Enter a number (or 'stop'): ")
        if value == "stop":
            break
        insert_sorted(numbers, int(value))

    print(numbers)


if __name__ == "__main__":
    main()
