# Q23. Lower of Two Prices
# Question
# Write a program that reads two nonnegative integer prices. Assign the lower price to a
# variable using a conditional expression. If they are equal, use that value. Print the
# chosen price.
# Sample input
# 280 250
# Sample output
# 250

first_text, second_text = input().split()
first = int(first_text)
second = int(second_text)
price = first if first <= second else second
print(price)


# Explanation
# Choose the first price when it is lower or equal. Otherwise use the second.
