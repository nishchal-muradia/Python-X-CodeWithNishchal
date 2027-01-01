# Q9. Product Display
# Question
# Write a program with a Product class that stores a name and unit price. Define __str__
# so printing the object shows the name and price with two decimal places. Read the name
# and price on separate lines.
# Sample input
# Notebook
# 45.5
# Sample output
# Notebook (Rs. 45.50)

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} (Rs. {self.price:.2f})"


name = input()
price = float(input())
print(Product(name, price))


# Explanation
# print calls the object's __str__ method to get its display text.
