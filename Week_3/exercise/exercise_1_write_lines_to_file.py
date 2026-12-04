"""
Lab 3 (File I/O) — Exercise 1: Write Lines to a File
Write a program that takes in a filename, then takes in a series of
lines of input until a blank line is entered, writing each line to
the file with the given name. After the blank line is entered,
properly close the file before ending the program.
"""


def main():
    filename = input("Enter filename: ")
    file = open(filename, "w")
    while True:
        line = input("Enter a line (blank to stop): ")
        if line == "":
            break
        file.write(line + "\n")
    file.close()
    print(f"Saved to {filename}")


if __name__ == "__main__":
    main()
