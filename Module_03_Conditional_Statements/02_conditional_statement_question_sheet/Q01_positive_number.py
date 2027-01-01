# Q1. Positive Number
# Question
# Use if statements. Read a number and print Positive only if it is positive.
# Sample input
# 8
# Sample output
# Positive

try:
    number = float(input())
except ValueError:
    print("Invalid input")
else:
    if number > 0:
        print("Positive")


# Explanation
# Only a number strictly greater than zero passes the test.
