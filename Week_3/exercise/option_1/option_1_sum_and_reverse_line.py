"""
Lab 3 (File I/O) — Option 1

Task 1. The input file contains two integers, each on a separate
line. Output their sum to the output file.

Task 2. The input file contains a single text string, possibly
containing spaces. Print this line in reverse order. The line in the
input file ends with the end of line character '\\n'.
"""


def sum_two_lines(input_filename, output_filename):
    with open(input_filename, "r") as file:
        a = int(file.readline())
        b = int(file.readline())
    with open(output_filename, "w") as file:
        file.write(f"{a + b}\n")


def print_reversed_line(input_filename):
    with open(input_filename, "r") as file:
        line = file.readline().rstrip("\n")
    print(line[::-1])


def main():
    sum_two_lines("input1.txt", "output1.txt")
    print_reversed_line("input2.txt")


if __name__ == "__main__":
    main()
