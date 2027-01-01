# Q11. Read the First Line
# Question
# Write a program that reads a filename, opens it with with, and prints its first line
# without the trailing newline. Catch FileNotFoundError and print File not found. Print
# Empty file if the file has no lines.
# Sample input
# missing.txt, which does not exist
# Sample output
# File not found

filename = input()
try:
    with open(filename, encoding="utf-8") as file:
        first_line = file.readline()
    if first_line == "":
        print("Empty file")
    else:
        print(first_line.rstrip("\n"))
except FileNotFoundError:
    print("File not found")


# Explanation
# readline() returns an empty string at the end of an empty file. A blank first line still
# contains a newline.
