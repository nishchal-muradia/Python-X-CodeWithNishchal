# Q22. Stock Status
# Question
# Write a program that reads a nonnegative stock count. Use one conditional expression to
# store Sold out for 0 and In stock otherwise. Print the stored label.
# Sample input
# 0
# Sample output
# Sold out

stock = int(input())
label = "Sold out" if stock == 0 else "In stock"
print(label)


# Explanation
# The expression chooses one label based on whether the stock is zero.
