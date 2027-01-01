# Q16. Group by First Letter
# Question
# Write a program that reads lowercase words on one line and groups them into lists using
# their first letters as keys. Sort keys alphabetically and preserve input order within
# each group. Print the key and list on each line.
# Sample input
# mango apple mint apricot
# Sample output
# a ['apple', 'apricot']
# m ['mango', 'mint']

words = input().split()
groups = {}
for word in words:
    letter = word[0]
    if letter not in groups:
        groups[letter] = []
    groups[letter].append(word)
for letter in sorted(groups):
    print(letter, groups[letter])


# Explanation
# Create one list for each initial letter and append words as they arrive.
