# Q8. Formatted Receipt Line
# Question
# Write a program that reads a product name and a nonnegative unit price on separate
# lines. Use str.format() to print the value to two decimal places in the given format.
# Sample input
# Pen
# 8
# Sample output
# Pen costs Rs. 8.00

product = input()
price = float(input())
print("{} costs Rs. {:.2f}".format(product, price))


# Explanation
# The format method fills the placeholders, and .2f gives two decimal places.
