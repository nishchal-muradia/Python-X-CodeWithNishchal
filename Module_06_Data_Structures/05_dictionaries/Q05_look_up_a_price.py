# Q5. Look Up a Price
# Question
# Write a program that stores the given product-price pairs in a dictionary. Read a
# product name and print its price, or Unknown product if the key is absent.
# Sample input
# Fixed prices: pen=10, notebook=45, eraser=5. Query: notebook
# Sample output
# 45

prices = {"pen": 10, "notebook": 45, "eraser": 5}
product = input()
print(prices.get(product, "Unknown product"))


# Explanation
# get returns the fallback text when the product is missing.
