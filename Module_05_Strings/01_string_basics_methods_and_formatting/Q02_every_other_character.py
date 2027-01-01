# Q2. Every Other Character
# Question
# Write a program that reads a line and prints the characters at positions 0, 2, 4 and so
# on, using slicing. Print an empty line for an empty input.
# Sample input
# Python
# Sample output
# Pto

text = input()
print(text[::2])


# Explanation
# A slicing step of 2 picks every other character, starting at index 0.
