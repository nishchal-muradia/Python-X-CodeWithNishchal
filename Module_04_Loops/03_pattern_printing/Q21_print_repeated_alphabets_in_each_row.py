# Q21. Print Repeated Alphabets in Each Row
# Question
# Read the number of rows N. Print Repeated Alphabets in Each Row.
# Sample input
# 5
# Sample output
# A
# BB
# CCC
# DDDD
# EEEEE

size = int(input())
for row in range(1, size + 1):
    letter = chr(ord("A") + (row - 1) % 26)
    print(letter * row)


# Explanation
# Choose one letter for the row and repeat it the required number of times.
