# Q24. Fallback Name
# Question
# Write a program that reads a name and removes surrounding spaces. Use a conditional
# expression to choose the trimmed name when it is nonempty or Guest otherwise. Print the
# result.
# Sample input
# A blank line
# Sample output
# Guest

name = input().strip()
display_name = name if name else "Guest"
print(display_name)


# Explanation
# strip removes spaces at either end. Use Guest if the trimmed name is empty.
