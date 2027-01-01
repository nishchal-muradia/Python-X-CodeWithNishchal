# Q1. Positional Order Matters
# Question
# Write a program that defines subtract(a, b). Read two integers and print the result for
# the given order, then for the reversed order.
# Sample input
# 9 4
# Sample output
# 5
# -5

def subtract(a, b):
    return a - b


first, second = map(int, input().split())
print(subtract(first, second))
print(subtract(second, first))


# Explanation
# With positional arguments, the first value goes into a and the second goes into b.
