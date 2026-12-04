"""
Lab 3 (File I/O) — Option 2

Task 1. The input file contains two integers that can be separated
by spaces and/or line ends. Output their sum to the output file.
Note: read the entire file into a string with read() and split it
into parts with split().

Task 2. Print all the lines of the file in reverse order. Read the
list of all rows using readlines(). The last line of the input file
must end with the character '\\n'.
"""


def sum_two_numbers(input_filename, output_filename):
    with open(input_filename, "r") as file:
        a, b = map(int, file.read().split())
    with open(output_filename, "w") as file:
        file.write(f"{a + b}\n")


def print_lines_reversed(input_filename):
    with open(input_filename, "r") as file:
        lines = file.readlines()
    for line in reversed(lines):
        print(line, end="")


def main():
    sum_two_numbers("input1.txt", "output1.txt")
    print_lines_reversed("input2.txt")


if __name__ == "__main__":
    main()
