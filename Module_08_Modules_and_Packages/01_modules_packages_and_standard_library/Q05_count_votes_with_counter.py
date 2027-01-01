# Q5. Count Votes with Counter
# Question
# Write a program that reads a nonempty line of space-separated names. Use
# collections.Counter to print each name and vote count alphabetically.
# Sample input
# Ira Dev Ira Asha Dev Ira
# Sample output
# Asha 1
# Dev 2
# Ira 3

from collections import Counter

votes = input().split()
totals = Counter(votes)
for name in sorted(totals):
    print(name, totals[name])


# Explanation
# Counter counts votes by name. Sort the names for alphabetical output.
