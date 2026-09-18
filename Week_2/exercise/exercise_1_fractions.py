"""
Laboratory Work 2 — Exercise 1: Fractions
Fractions are represented as tuples (numerator, denominator).
Write functions to multiply two fractions, divide two fractions, and find
the smallest fraction in a list. Then run a small command-line interface
that lets the user try all three operations.
"""


def multiply_fractions(a, b):
    return (a[0] * b[0], a[1] * b[1])


def divide_fractions(a, b):
    return (a[0] * b[1], a[1] * b[0])


def smallest_fraction(fractions):
    return min(fractions, key=lambda f: f[0] / f[1])


def read_fraction(prompt):
    numerator, denominator = input(prompt).split("/")
    return (int(numerator), int(denominator))


def main():
    f1 = read_fraction("Enter first fraction (num/den): ")
    f2 = read_fraction("Enter second fraction (num/den): ")

    print(f"{f1} * {f2} = {multiply_fractions(f1, f2)}")
    print(f"{f1} / {f2} = {divide_fractions(f1, f2)}")

    count = int(input("How many fractions to compare for the smallest? "))
    fractions = [read_fraction(f"Fraction {i + 1} (num/den): ") for i in range(count)]
    print(f"Smallest fraction: {smallest_fraction(fractions)}")


if __name__ == "__main__":
    main()
