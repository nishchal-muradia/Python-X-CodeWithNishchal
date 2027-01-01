# Q1. Safe Integer Conversion
# Question
# Write a program that reads one line and tries to convert it with int(). Print the
# integer doubled on success or Enter a whole number on ValueError.
# Sample input
# twelve
# Sample output
# Enter a whole number

text = input()
try:
    number = int(text)
    print(number * 2)
except ValueError:
    print("Enter a whole number")


# Explanation
# int() raises ValueError when the text cannot be converted to a whole number.
