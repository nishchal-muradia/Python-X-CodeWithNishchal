# Q11. Adjust the Stock Count
# Question
# Write a program that reads opening stock, units delivered and units sold as three
# nonnegative integers. Use += and -= to update one stock variable. Assume sales never
# exceed the available units. Print the final stock.
# Sample input
# 10 6 4
# Sample output
# 12

stock_text, delivered_text, sold_text = input().split()
stock = int(stock_text)
delivered = int(delivered_text)
sold = int(sold_text)
stock += delivered
stock -= sold
print(stock)


# Explanation
# Add the delivery to stock, then subtract the number of items sold.
