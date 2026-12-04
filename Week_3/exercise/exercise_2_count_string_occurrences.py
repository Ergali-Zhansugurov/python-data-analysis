"""
Lab 3 (File I/O) — Exercise 2: Count String Occurrences in a File
Write a program that takes in a filename and a string as input, then
prints how many times that string appears inside the chosen file. If
the file does not exist, keep asking for a filename until one is
given that exists. Use this script's own source file as test input.
"""


def count_occurrences(filename, target):
    with open(filename, "r") as file:
        return file.read().count(target)


def ask_existing_filename():
    while True:
        filename = input("Enter filename: ")
        try:
            open(filename, "r").close()
            return filename
        except FileNotFoundError:
            print("File not found, try again.")


def main():
    filename = ask_existing_filename()
    target = input("Enter string to search: ")
    count = count_occurrences(filename, target)
    print(f"'{target}' appears {count} times in {filename}")


if __name__ == "__main__":
    main()
