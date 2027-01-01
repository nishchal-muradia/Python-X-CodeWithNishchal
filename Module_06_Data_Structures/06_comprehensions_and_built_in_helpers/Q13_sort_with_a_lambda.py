# Q13. Sort with a Lambda
# Question
# Write a program that reads space-separated words and uses a lambda as the sorting key.
# Sort by the final letter of each word. Assume all words are lowercase and keep the
# original order when the final letters tie.
# Sample input
# pear plum fig lime
# Sample output
# lime fig plum pear

words = input().split()
ordered = sorted(words, key=lambda word: word[-1])
print(" ".join(ordered))


# Explanation
# The lambda returns the last letter of each word. Equal keys keep their input order.
