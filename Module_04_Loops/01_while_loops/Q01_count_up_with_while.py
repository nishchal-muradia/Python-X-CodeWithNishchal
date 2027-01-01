# Q1. Count Up with While
# Question
# Write a program that reads a positive integer n. Use a counter and a while loop to print
# 1 through n on one line, separated by spaces.
# Sample input
# 5
# Sample output
# 1 2 3 4 5

limit = int(input())
number = 1
values = []
while number <= limit:
    values.append(str(number))
    number += 1
print(" ".join(values))


# Explanation
# Start the counter at 1 and increase it after saving each number. Join the saved text
# with spaces.
