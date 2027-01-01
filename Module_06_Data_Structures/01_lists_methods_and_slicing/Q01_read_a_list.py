# Q1. Read a List
# Question
# Write a program that reads one line of space-separated integers, stores them in a list
# and prints the list in Python's list format. A blank line should produce an empty list.
# Sample input
# 8 -3 5
# Sample output
# [8, -3, 5]

numbers = list(map(int, input().split()))
print(numbers)


# Explanation
# Split the line into pieces, convert the pieces to integers and collect them in a list.
