# Q12. Character Frequencies
# Question
# Write a program that reads a lowercase word and prints one line per distinct character
# containing its count. Print characters in alphabetical order.
# Sample input
# banana
# Sample output
# a 3
# b 1
# n 2

word = input()
counts = {}
for letter in word:
    counts[letter] = counts.get(letter, 0) + 1
for letter in sorted(counts):
    print(letter, counts[letter])


# Explanation
# Use a dictionary to count each character, then sort the distinct letters before
# printing.
