# Q1. Override One Calculation
# Question
# Write a program with a Delivery class whose fee method returns 30. Define
# ExpressDelivery to override the method and return 60. Read standard or express, create
# the corresponding object and print the return value of the same method call.
# Sample input
# express
# Sample output
# 60

class Delivery:
    def fee(self):
        return 30


class ExpressDelivery(Delivery):
    def fee(self):
        return 60


choice = input()
if choice == "express":
    delivery = ExpressDelivery()
else:
    delivery = Delivery()
print(delivery.fee())


# Explanation
# Both objects offer fee. The express object uses its overridden version.
