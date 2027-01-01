# Q5. Username from Email
# Question
# Write a program that reads an address containing exactly one @. Print the text before @
# in lowercase. Assume both parts of the address are nonempty.
# Sample input
# Dev.Patel@example.com
# Sample output
# dev.patel

address = input()
username, domain = address.split("@")
print(username.lower())


# Explanation
# Split at the at sign and convert the part before it to lowercase.
