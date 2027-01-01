# Q2. Halve Until Small
# Question
# Write a program that reads a positive integer. Use a while loop to replace it with its
# floor quotient by 2 until it reaches 1. Print the number of replacements.
# Sample input
# 13
# Sample output
# 3

number = int(input())
steps = 0
while number > 1:
    number //= 2
    steps += 1
print(steps)


# Explanation
# Each loop replaces the number with its floor quotient and counts one replacement.
