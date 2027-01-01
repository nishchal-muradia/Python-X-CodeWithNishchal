# Q3. Share Chocolates
# Question
# Write a program that reads a nonnegative number of chocolates and a positive number of
# children. Use floor division and remainder to print how many chocolates each child gets
# and how many are left.
# Sample input
# 29 6
# Sample output
# Each: 4
# Left: 5

chocolates_text, children_text = input().split()
chocolates = int(chocolates_text)
children = int(children_text)
print("Each:", chocolates // children)
print("Left:", chocolates % children)


# Explanation
# Floor division gives the amount per child. The remainder gives what is left.
