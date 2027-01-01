# Q20. Stock Shortages
# Question
# Write a program that stores the given stock and minimum levels in nested dictionary
# records. Print each item whose stock is below its minimum, followed by the number of
# units needed. Sort printed items alphabetically. Print No shortages if none qualify.
# Sample input
# pen: stock 2, minimum 5. book: stock 4, minimum 4. bag: stock 1, minimum 3
# Sample output
# bag 2
# pen 3

inventory = {
    "pen": {"stock": 2, "minimum": 5},
    "book": {"stock": 4, "minimum": 4},
    "bag": {"stock": 1, "minimum": 3},
}
found = False
for item in sorted(inventory):
    record = inventory[item]
    needed = record["minimum"] - record["stock"]
    if needed > 0:
        print(item, needed)
        found = True
if not found:
    print("No shortages")


# Explanation
# A positive difference between the minimum and actual stock is a shortage.
