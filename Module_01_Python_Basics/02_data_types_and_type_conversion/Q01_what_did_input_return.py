# Q1. What Did input() Return?
# Question
# Write a program that reads a whole number as text. Print the name of its type before
# conversion and after converting it with int().
# Sample input
# 42
# Sample output
# str
# int

text = input()
print(type(text).__name__)
number = int(text)
print(type(number).__name__)


# Explanation
# input() returns a string. int() converts the text to a whole number.
