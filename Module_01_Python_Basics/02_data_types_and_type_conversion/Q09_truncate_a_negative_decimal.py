# Q9. Truncate a Negative Decimal
# Question
# Write a program that reads a decimal number using float(), then converts it with int().
# Print the original numeric value and the resulting integer on separate lines.
# Sample input
# -7.8
# Sample output
# -7.8
# -7

number = float(input())
print(number)
print(int(number))


# Explanation
# int() drops the fractional part, moving the value toward zero.
