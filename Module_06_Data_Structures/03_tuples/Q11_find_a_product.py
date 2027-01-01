# Q11. Find a Product
# Question
# Write a program that reads a product code and searches the given list of (code, name,
# price) tuples. Unpack each record. Print the matching name and price, or Not found.
# Sample input
# Query: B2. Records: [('A1', 'Pen', 10), ('B2', 'Book', 50)]
# Sample output
# Book 50

target = input()
products = [("A1", "Pen", 10), ("B2", "Book", 50)]
for code, name, price in products:
    if code == target:
        print(name, price)
        break
else:
    print("Not found")


# Explanation
# Unpack each tuple as you search. Stop at the matching code.
