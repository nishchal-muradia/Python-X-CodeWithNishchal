# Q4. Savings Goal
# Question
# Write a program that reads an opening balance, positive weekly deposit and target, all
# whole rupee amounts. Deposit once per loop until the balance meets or exceeds the
# target. Print the number of weeks, including 0 if the starting balance already
# qualifies.
# Sample input
# 100 75 300
# Sample output
# 3

balance_text, deposit_text, target_text = input().split()
balance = int(balance_text)
deposit = int(deposit_text)
target = int(target_text)
weeks = 0
while balance < target:
    balance += deposit
    weeks += 1
print(weeks)


# Explanation
# Each loop adds one weekly deposit. Stop as soon as the target is reached.
