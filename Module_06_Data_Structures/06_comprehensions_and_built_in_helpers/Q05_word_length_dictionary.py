# Q5. Word Length Dictionary
# Question
# Write a program that reads space-separated words. Use a dictionary comprehension to map
# each word to its length. Print the dictionary with keys in first appearance order;
# repeated words should appear once.
# Sample input
# pen book pen bag
# Sample output
# {'pen': 3, 'book': 4, 'bag': 3}

words = input().split()
lengths = {word: len(word) for word in words}
print(lengths)


# Explanation
# The dictionary comprehension maps each word to its length. Repeated keys keep their
# original position.
