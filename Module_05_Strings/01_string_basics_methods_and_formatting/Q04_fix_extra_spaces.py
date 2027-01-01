# Q4. Fix Extra Spaces
# Question
# Write a program that reads a line with uneven spacing. Print the words separated by a
# single space, with no leading or trailing spaces. Leave the spelling and case of each
# word as entered.
# Sample input
# "  learn   Python  today  "
# Sample output
# "learn Python today"

words = input().split()
print(" ".join(words))


# Explanation
# split() removes empty gaps between words. Join the words back with one space.
