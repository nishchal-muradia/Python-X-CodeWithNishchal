# Q9. Build a Small Package
# Question
# Write a program with a package named shop containing __init__.py and billing.py. Define
# subtotal(price, quantity) in billing.py. In a separate main.py, import it using the
# package path, read two nonnegative integers and print the result.
# Sample input
# Run main.py from the directory containing shop. Input: 25 3
# Sample output
# 75

from shop.billing import subtotal

price, quantity = map(int, input().split())
print(subtotal(price, quantity))


# Explanation
# The import path shop.billing means billing.py inside the shop package.
