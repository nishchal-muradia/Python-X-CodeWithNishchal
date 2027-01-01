# Q1. Read a Balance Through a Property
# Question
# Create a Wallet class that stores a nonnegative integer balance in an attribute named
# _balance. Expose it through a read-only property named balance. Read the starting
# amount, create a wallet, and print its property value.
# Sample input
# 250
# Sample output
# 250

class Wallet:
    def __init__(self, balance):
        self._balance = balance

    @property
    def balance(self):
        return self._balance


wallet = Wallet(int(input()))
print(wallet.balance)


# Explanation
# The property lets callers read the stored balance. It has no setter.
