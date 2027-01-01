# Q9. Head, Middle and Tail
# Question
# Write a program that reads at least two space-separated words and packs them into a
# tuple. Use starred unpacking and print the first word, the list of middle words and the
# last word.
# Sample input
# red blue green yellow
# Sample output
# red
# ['blue', 'green']
# yellow

words = tuple(input().split())
first, *middle, last = words
print(first)
print(middle)
print(last)


# Explanation
# Starred unpacking collects everything between the first and last items in a list.
