# Q5. Type Match
# Question
# Write a program that stores the three supplied values. For each one, print its type name
# and whether it is a string using isinstance().
# Sample input
# Fixed values: 7, "7", None
# Sample output
# int False
# str True
# NoneType False

for value in [7, "7", None]:
    print(type(value).__name__, isinstance(value, str))


# Explanation
# isinstance(value, str) tells you whether a value is a string.
