# Q1. Count Up
# Question
# Write a program that reads a positive integer n. Use a for loop and range() to print the
# integers from 1 to n, separated by single spaces.
# Sample input
# 4
# Sample output
# 1 2 3 4

limit = int(input())
values = []
for number in range(1, limit + 1):
    values.append(str(number))
print(" ".join(values))


# Explanation
# The stop value is excluded, so use n + 1 to include n.
