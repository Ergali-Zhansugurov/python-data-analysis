"""
Practice 3 (Functions) — Exercise 3: Russian Peasant Multiplication
Russian peasant multiplication multiplies two integers by repeatedly
halving one factor (discarding the remainder) while doubling the
other, until the halved factor reaches 1, summing the doubled values
that correspond to odd halved factors. Example: 8 x 38 = 304.

Implement multiply() twice:
  1. multiply_recursive(a, b) - using the recursive definition.
  2. multiply_iterative(a, b) - using a while loop (non-recursive).
"""


def multiply_recursive(a, b):
    if a == 0:
        return 0
    if a == 1:
        return b
    elif a % 2 == 0:
        return multiply_recursive(a // 2, b * 2)
    else:
        return b + multiply_recursive(a // 2, b * 2)


def multiply_iterative(a, b):
    result = 0
    while a > 0:
        if a % 2 == 1:
            result += b
        a //= 2
        b *= 2
    return result

def main():
    a = int(input("Enter first factor: "))
    b = int(input("Enter second factor: "))
    print(f"Recursive: {a} x {b} = {multiply_recursive(a, b)}")
    print(f"Iterative: {a} x {b} = {multiply_iterative(a, b)}")


if __name__ == "__main__":
    main()
