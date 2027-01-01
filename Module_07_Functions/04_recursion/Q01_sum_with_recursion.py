# Q1. Sum with Recursion
# Question
# Write a program that defines a recursive sum_to(n) which returns the sum of 1 through n.
# Read a number from 0 through 100. For the base case n == 0, return 0. Print the result.
# Sample input
# 5
# Sample output
# 15

def sum_to(n):
    if n == 0:
        return 0
    return n + sum_to(n - 1)


print(sum_to(int(input())))


# Explanation
# Each call adds n to the smaller sum. The call with 0 ends the recursion.
