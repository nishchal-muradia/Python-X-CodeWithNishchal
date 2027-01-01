# Q8. Read the Same File Three Ways
# Question
# Write a program that opens a UTF-8 file separately for each operation. Print what
# read(), readline(), and readlines() return in that order. Print each return value with
# repr() so newlines are visible.
# Sample input
# File contains "red\nblue\n"
# Sample output
# 'red\nblue\n'
# 'red\n'
# ['red\n', 'blue\n']

path = input()
with open(path, encoding="utf-8") as file:
    print(repr(file.read()))

with open(path, encoding="utf-8") as file:
    print(repr(file.readline()))

with open(path, encoding="utf-8") as file:
    print(repr(file.readlines()))


# Explanation
# Each open starts again at the beginning. repr shows newlines as escape sequences.
