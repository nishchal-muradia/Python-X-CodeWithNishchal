# Q1. Hide a Multi-Step Calculation
# Question
# Create a Bill class with a public method total(). The method should use a helper to
# calculate unit price times quantity, then subtract a fixed 10 rupee discount. Assume the
# subtotal is at least 10. From outside the class, call only total() to print the result.
# Sample input
# 45 2
# Sample output
# 80

class Bill:
    def __init__(self, price, quantity):
        self.price = price
        self.quantity = quantity

    def _subtotal(self):
        return self.price * self.quantity

    def total(self):
        return self._subtotal() - 10


price, quantity = map(int, input().split())
bill = Bill(price, quantity)
print(bill.total())


# Explanation
# total handles both parts of the calculation, so the caller does not need to call the
# subtotal helper.
