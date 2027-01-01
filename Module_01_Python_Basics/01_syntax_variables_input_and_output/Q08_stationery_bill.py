# Q8. Stationery Bill
# Question
# Write a program that reads an item name, quantity and unit price on separate lines.
# Print the name and total cost as shown, with exactly two decimal places. Assume quantity
# and price are nonnegative.
# Sample input
# Notebook
# 3
# 45.5
# Sample output
# Notebook: Rs. 136.50

item = input()
quantity = int(input())
price = float(input())
total = quantity * price
print(f"{item}: Rs. {total:.2f}")


# Explanation
# Multiply quantity by unit price. The .2f format shows two decimal places.
