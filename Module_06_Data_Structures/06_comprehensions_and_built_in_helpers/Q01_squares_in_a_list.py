# Q1. Squares in a List
# Question
# Write a program that reads one line of space-separated integers and uses a list
# comprehension to create a list of their squares. A blank line produces an empty list.
# Sample input
# -2 0 3
# Sample output
# [4, 0, 9]

numbers = list(map(int, input().split()))
squares = [number ** 2 for number in numbers]
print(squares)


# Explanation
# The comprehension makes one square for each input number.
