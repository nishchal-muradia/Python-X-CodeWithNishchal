# Q17. PIN and Balance
# Question
# Write a program that reads a PIN as text and then an integer account balance. If the PIN
# is 0427, use a nested condition to print Available when the balance is positive or Empty
# otherwise. Print Incorrect PIN if the PIN is wrong.
# Sample input
# 0427
# 0
# Sample output
# Empty

pin = input()
balance = int(input())
if pin == "0427":
    if balance > 0:
        print("Available")
    else:
        print("Empty")
else:
    print("Incorrect PIN")


# Explanation
# Keep the PIN as text to preserve its leading zero. Check the balance only for a correct
# PIN.
