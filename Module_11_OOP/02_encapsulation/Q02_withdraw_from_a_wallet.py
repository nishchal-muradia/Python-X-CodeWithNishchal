# Q2. Withdraw from a Wallet
# Question
# Write a program with a Wallet class. Construct it with a nonnegative integer balance.
# Add a method that withdraws a positive amount only when the balance is sufficient and
# returns a Boolean indicating success. Print Approved or Declined followed by the final
# balance.
# Sample input
# Balance: 100. Withdrawal: 120
# Sample output
# Declined
# Balance: 100

class Wallet:
    def __init__(self, balance):
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    def withdraw(self, amount):
        if amount > self._balance:
            return False
        self._balance -= amount
        return True


balance = int(input())
amount = int(input())
wallet = Wallet(balance)
if wallet.withdraw(amount):
    print("Approved")
else:
    print("Declined")
print("Balance:", wallet.balance)


# Explanation
# A withdrawal changes the balance only when the wallet holds enough money.
