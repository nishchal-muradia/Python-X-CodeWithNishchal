# Q47. Ternary Number Sign
# Question
# Use a conditional expression. Read an integer and print Positive, Negative, or Zero.
# Sample input
# 0
# Sample output
# Zero

try:
    number = int(input())
except ValueError:
    print("Invalid input")
else:
    label = "Positive" if number > 0 else ("Negative" if number < 0 else "Zero")
    print(label)


# Explanation
# The second conditional expression distinguishes negative numbers from zero.
