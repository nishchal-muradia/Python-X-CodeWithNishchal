# Q10. Longest Word With Stable Ties
# Question
# Write a program that reads a nonempty line of space-separated words and uses max() with
# a key to find the longest one. If several have the same maximum length, print the first
# one entered.
# Sample input
# pen mango apple tea
# Sample output
# mango

words = input().split()
print(max(words, key=len))


# Explanation
# max compares word lengths and keeps the first item when the greatest lengths are tied.
