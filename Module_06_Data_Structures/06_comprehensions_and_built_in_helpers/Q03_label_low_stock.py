# Q3. Label Low Stock
# Question
# Write a program that reads nonnegative stock counts. Use a conditional expression inside
# a list comprehension to label each count as Reorder below 5 or OK otherwise. Print the
# labels as a list.
# Sample input
# 0 5 4 12
# Sample output
# ['Reorder', 'OK', 'Reorder', 'OK']

stock = list(map(int, input().split()))
labels = ["Reorder" if count < 5 else "OK" for count in stock]
print(labels)


# Explanation
# The expression chooses a label for each item while the comprehension builds the list.
