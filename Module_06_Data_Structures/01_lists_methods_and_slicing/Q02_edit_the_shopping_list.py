# Q2. Edit the Shopping List
# Question
# Write a program that reads comma-separated item names with at least two entries. Remove
# the first item, replace the new first item with milk and append apples. Print the final
# list.
# Sample input
# rice,bread,tea
# Sample output
# ['milk', 'tea', 'apples']

items = input().split(",")
items.pop(0)
items[0] = "milk"
items.append("apples")
print(items)


# Explanation
# Remove index 0, change the new item at index 0, then append at the end.
