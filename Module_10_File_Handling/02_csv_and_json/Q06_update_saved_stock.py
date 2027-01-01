# Q6. Update Saved Stock
# Question
# Write a program that reads the path of an existing JSON object mapping product names to
# integer counts. Read one product and an integer delivery amount on separate lines. Add
# the amount, starting from 0 for a new product. Save the resulting object back to the
# same path and print the updated quantity.
# Sample input
# Existing JSON: {"pen": 2}. Product: book. Delivery: 4
# Sample output
# Console: 4. Updated JSON: {"pen": 2, "book": 4}.

import json

path = input()
product = input()
delivery = int(input())

with open(path, encoding="utf-8") as file:
    stock = json.load(file)

stock[product] = stock.get(product, 0) + delivery

with open(path, "w", encoding="utf-8") as file:
    json.dump(stock, file)

print(stock[product])


# Explanation
# Load the existing counts, update the selected product, then write the whole dictionary
# back.
