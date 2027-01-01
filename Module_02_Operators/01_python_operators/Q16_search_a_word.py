# Q16. Search a Word
# Question
# Write a program that reads a word and a single character on separate lines. Use in and
# not in to print whether the character is present and whether it is absent. Comparisons
# are case-sensitive.
# Sample input
# Mango
# m
# Sample output
# Present: False
# Absent: True

word = input()
letter = input()
print("Present:", letter in word)
print("Absent:", letter not in word)


# Explanation
# in checks for the exact character. not in tests the opposite.
