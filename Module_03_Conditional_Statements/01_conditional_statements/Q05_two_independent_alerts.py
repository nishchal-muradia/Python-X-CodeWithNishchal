# Q5. Two Independent Alerts
# Question
# Write a program that reads a nonnegative stock count. Use two separate if statements:
# print Reorder when stock is at most 5 and print Out of stock when it is 0. Both messages
# can appear.
# Sample input
# 0
# Sample output
# Reorder
# Out of stock

stock = int(input())
if stock <= 5:
    print("Reorder")
if stock == 0:
    print("Out of stock")


# Explanation
# The checks are independent. A stock of zero passes both.
