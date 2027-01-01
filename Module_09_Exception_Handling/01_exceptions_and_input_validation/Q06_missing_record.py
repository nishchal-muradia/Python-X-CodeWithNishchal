# Q6. Missing Record
# Question
# Write a program using the given dictionary and direct key lookup. Read a product code
# and print its description. Catch KeyError and print Unknown code for missing keys.
# Sample input
# Catalog: A1=Notebook, B2=Pencil. Query: C3
# Sample output
# Unknown code

catalog = {"A1": "Notebook", "B2": "Pencil"}
code = input()
try:
    print(catalog[code])
except KeyError:
    print("Unknown code")


# Explanation
# Direct lookup raises KeyError when the code is not in the dictionary.
