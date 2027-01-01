# Q2. Is the Name Registered?
# Question
# Given the set below, read a name and use in to print True if it is in the set or False
# if it is absent.
# Sample input
# Set: {'Ira', 'Dev', 'Ria'}. Query: Kabir
# Sample output
# False

registered = {"Ira", "Dev", "Ria"}
name = input()
print(name in registered)


# Explanation
# in checks whether the input name is present in the set.
