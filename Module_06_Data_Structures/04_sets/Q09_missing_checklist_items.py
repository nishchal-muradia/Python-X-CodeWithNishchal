# Q9. Missing Checklist Items
# Question
# Write a program that reads the required items on one line and packed items on another.
# Print a sorted list of required items that are missing. Each item is a single lowercase
# word.
# Sample input
# charger bottle tickets
# tickets bottle cap
# Sample output
# ['charger']

required = set(input().split())
packed = set(input().split())
print(sorted(required - packed))


# Explanation
# Subtract packed items from required items to get the missing ones.
