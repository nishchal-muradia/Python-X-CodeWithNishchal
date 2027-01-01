# Q13. Comments and Indentation
# Question
# Write a program with a short module docstring describing the script and two consecutive
# # comment lines. Read an integer and print Started, then print the integer doubled.
# Indent only code that belongs inside a block; the two print statements in this exercise
# are at the top level.
# Sample input
# 6
# Sample output
# Started
# 12

"""Read a number and print twice its value."""

# Read one whole number.
# The two print statements run at the top level.
number = int(input())
print("Started")
print(number * 2)


# Explanation
# The opening string documents the script. Comments are ignored when Python runs the code.
