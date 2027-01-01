# Q6. Read an Optional Stock Count
# Question
# Write a program that reads one product name and uses get() to print its count, with a
# default value of 0. Then print whether the product was present as a key.
# Sample input
# Stock: {'pen': 0, 'book': 4}. Query: pen
# Sample output
# 0
# True

stock = {"pen": 0, "book": 4}
product = input()
print(stock.get(product, 0))
print(product in stock)


# Explanation
# get provides the count. The membership check distinguishes a missing key from a stored
# count of zero.
