# Q8. Undo a Sale Count
# Question
# Write a program with the fixed stock records shown. Read an item and use pop() with a
# default of 0 to remove it. Print the count removed and the sorted list of remaining item
# names.
# Sample input
# Stock: {'pen': 3, 'book': 2}. Query: pen
# Sample output
# Removed: 3
# Remaining: ['book']

stock = {"pen": 3, "book": 2}
product = input()
removed = stock.pop(product, 0)
print("Removed:", removed)
print("Remaining:", sorted(stock))


# Explanation
# pop removes the product and gives back its count, or returns zero if it was absent.
