"""
Laboratory Work 2 — Exercise 2: Split Numbers
Take in numbers as input until "stop" is entered. Split the numbers into
three lists: all numbers, even numbers, and odd numbers. Print all three
lists, plus each list's sum and average. Assume all input values are integers.
"""


def print_stats(name, numbers):
    total = sum(numbers)
    average = total / len(numbers) if numbers else 0
    print(f"{name}: {numbers}")
    print(f"{name} sum: {total}, average: {average}")


def main():
    all_numbers = []
    even_numbers = []
    odd_numbers = []

    while True:
        value = input("Enter a number (or 'stop'): ")
        if value == "stop":
            break
        number = int(value)
        all_numbers.append(number)
        if number % 2 == 0:
            even_numbers.append(number)
        else:
            odd_numbers.append(number)

    print_stats("All numbers", all_numbers)
    print_stats("Even numbers", even_numbers)
    print_stats("Odd numbers", odd_numbers)


if __name__ == "__main__":
    main()
