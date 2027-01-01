# Q6. Count a Repeated Value
# Question
# Given the tuple shown, read one integer. Use the tuple's count() method to print how
# often the integer appears.
# Sample input
# Tuple: (7, 3, 7, 5, 7). Query: 7
# Sample output
# 3

values = (7, 3, 7, 5, 7)
number = int(input())
print(values.count(number))


# Explanation
# count() reports how many items equal the input number.
