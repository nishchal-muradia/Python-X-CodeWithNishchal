# Q11. Number Sign
# Question
# Write a program that reads an integer. Use an if-elif-else chain to print Positive,
# Negative or Zero.
# Sample input
# -9
# Sample output
# Negative

number = int(input())
if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")


# Explanation
# If the number is neither above nor below zero, it is zero.
