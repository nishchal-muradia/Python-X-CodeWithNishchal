# Q7. First Three Letters
# Question
# Write a program that reads a word of at least three letters. Print its first character
# using indexing, followed by its first three characters using slicing on the next line.
# Sample input
# mango
# Sample output
# m
# man

word = input()
print(word[0])
print(word[:3])


# Explanation
# Index 0 selects the first character. The slice stops before index 3.
