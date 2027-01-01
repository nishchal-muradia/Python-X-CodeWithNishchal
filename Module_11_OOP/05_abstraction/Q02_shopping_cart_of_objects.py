# Q2. Shopping Cart of Objects
# Question
# Write a program with an Item class storing name, unit price and quantity, and a Cart
# class storing Item objects. Read a positive count followed by one-word name, integer
# price and quantity per line. Print the sum of all line totals.
# Sample input
# 2
# pen 10 3
# book 50 2
# Sample output
# 130

class Item:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def total(self):
        return self.price * self.quantity


class Cart:
    def __init__(self):
        self.items = []

    def total(self):
        amount = 0
        for item in self.items:
            amount += item.total()
        return amount


cart = Cart()
count = int(input())
for index in range(count):
    name, price, quantity = input().split()
    cart.items.append(Item(name, int(price), int(quantity)))
print(cart.total())


# Explanation
# Each item calculates its own line total. The cart adds those line totals.
