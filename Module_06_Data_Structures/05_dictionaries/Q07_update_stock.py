# Q7. Update Stock
# Question
# Write a program that starts with the stock shown and reads an item name and number of
# added units. Increase its quantity if it exists, or create an entry if it is new. Print
# the updated quantity for the input item.
# Sample input
# Stock: pen=4, book=7. Delivery: pen 3
# Sample output
# 7

stock = {"pen": 4, "book": 7}
product, added = input().split()
stock[product] = stock.get(product, 0) + int(added)
print(stock[product])


# Explanation
# Start from the old quantity, using zero for a new product, then add the delivery.
