# Q2. Type Labels
# Question
# Write a program that stores an integer, a decimal, a Boolean and a missing value in four
# variables. Print each type name on a separate line.
# Sample input
# Fixed values: 12, 2.5, True, None
# Sample output
# int
# float
# bool
# NoneType

whole = 12
decimal = 2.5
ready = True
missing = None

print(type(whole).__name__)
print(type(decimal).__name__)
print(type(ready).__name__)
print(type(missing).__name__)


# Explanation
# type(value).__name__ gives the name of the type as text.
