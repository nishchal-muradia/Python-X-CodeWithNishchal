# Q10. Before and After
# Question
# Write a program that reads an opening stock count and a delivery count. Print the
# opening stock, then update the same stock variable and print the new stock.
# Sample input
# 12 5
# Sample output
# Before: 12
# After: 17

stock_text, delivery_text = input().split()
stock = int(stock_text)
delivery = int(delivery_text)
print("Before:", stock)
stock += delivery
print("After:", stock)


# Explanation
# Display the starting stock, add the delivery to the same variable, and display it again.
