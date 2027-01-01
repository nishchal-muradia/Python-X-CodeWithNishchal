# Q13. Merge Two Price Lists
# Question
# Write a program that creates the two given dictionaries and combines them. When both
# dictionaries contain the same product, use the price from the second. Print one product
# and price per line, alphabetically by product.
# Sample input
# First: pen=10, book=50. Second: book=55, bag=200
# Sample output
# bag 200
# book 55
# pen 10

first = {"pen": 10, "book": 50}
second = {"book": 55, "bag": 200}
first.update(second)
for product in sorted(first):
    print(product, first[product])


# Explanation
# update adds new prices and replaces prices for shared keys.
