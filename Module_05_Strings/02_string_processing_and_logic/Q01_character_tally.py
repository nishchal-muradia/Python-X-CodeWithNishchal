# Q1. Character Tally
# Question
# Write a program that reads a line of ASCII text. Count letters, digits, ordinary spaces
# and all other characters. Print the four counts in that order.
# Sample input
# Hi 2!
# Sample output
# Letters: 2
# Digits: 1
# Spaces: 1
# Other: 1

text = input()
letters = 0
digits = 0
spaces = 0
other = 0
for character in text:
    if character.isalpha():
        letters += 1
    elif character.isdigit():
        digits += 1
    elif character == " ":
        spaces += 1
    else:
        other += 1

print("Letters:", letters)
print("Digits:", digits)
print("Spaces:", spaces)
print("Other:", other)


# Explanation
# Each character belongs to one group, so each pass increases only one counter.
