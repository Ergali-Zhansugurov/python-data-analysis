"""
Practice 3 (Functions) — Exercise 1: Geometry Calculator
Write a Python script that lets the user do some basic geometry
calculations (e.g. area/perimeter/volume of shapes such as a circle,
rectangle, triangle, etc.). The values must be read from the keyboard,
and each kind of calculation must be done by its own function.
"""
import math


def rectangle_area(height, width):
    return height * width


def rectangle_perimeter(height, width):
    return 2 * (height + width)


def rectangle_diagonal(height, width):
    return math.sqrt(height ** 2 + width ** 2)


def circle_area(radius):
    return math.pi * radius ** 2


def circle_circumference(radius):
    return 2 * math.pi * radius


def right_triangle_area(height, base):
    return height * base / 2


def right_triangle_perimeter(height, base):
    return height + base + math.hypot(height, base)


def polygon_exterior_angle(sides):
    return 360 / sides


def polygon_interior_sum(sides):
    return (sides - 2) * 180


def polygon_interior_angle(sides):
    return polygon_interior_sum(sides) / sides


def polygon_area(sides, length):
    return sides * length ** 2 / (4 * math.tan(math.pi / sides))


def main():
    h = float(input("Enter height of a rectangle >>> "))
    w = float(input("Enter width of a rectangle >>> "))
    print()
    print(f"The area of a rectangle with height {h:g} and width {w:g} is {rectangle_area(h, w):g}.")
    print(f"The perimeter of a rectangle with height {h:g} and width {w:g} is {rectangle_perimeter(h, w):g}.")
    print(f"The length of the diagonal of a rectangle with height {h:g} and width {w:g} "
          f"is {rectangle_diagonal(h, w):f}.")
    print()

    r = float(input("Enter the radius of a circle >>> "))
    print()
    print(f"The area of a circle with radius {r:.2f} is {circle_area(r):.2f}.")
    print(f"The circumference of a circle with radius {r:.2f} is {circle_circumference(r):.2f}.")
    print()

    th = float(input("Enter the height of a right triangle >>> "))
    tb = float(input("Enter the base of a right triangle >>> "))
    print()
    print(f"The area of a right triangle with height {th:.2f} and base {tb:.2f} "
          f"is {right_triangle_area(th, tb):.2f}.")
    print(f"The perimeter of a triangle with height {th:.2f} and base {tb:.2f} "
          f"is {right_triangle_perimeter(th, tb):.2f}.")
    print()

    n = int(input("Enter the number of sides of a regular polygon as >>> "))
    s = float(input("Enter the length of the side of a regular polygon >>> "))
    print()
    print(f"The exterior angle of a regular polygon with {n} sides is {polygon_exterior_angle(n):.2f} degrees.")
    print(f"The interior angles of a regular polygon with {n} sides sum to {polygon_interior_sum(n):.2f} degrees.")
    print(f"Each interior angle of a regular polygon with {n} sides is {polygon_interior_angle(n):.2f} degrees.")
    print(f"The area of a regular polygon with {n} sides each {s:.2f} long is {polygon_area(n, s):.2f}.")


if __name__ == "__main__":
    main()
