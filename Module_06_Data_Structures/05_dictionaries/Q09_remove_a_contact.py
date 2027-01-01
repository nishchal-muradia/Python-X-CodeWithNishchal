# Q9. Remove a Contact
# Question
# Write a program that stores the given contacts. Read a name and remove it if present.
# Print Removed or Contact not found, then print the remaining names in a sorted list.
# Treat phone numbers as text.
# Sample input
# Contacts: Asha=0042, Dev=0091. Query: Asha
# Sample output
# Removed
# ['Dev']

contacts = {"Asha": "0042", "Dev": "0091"}
name = input()
if name in contacts:
    del contacts[name]
    print("Removed")
else:
    print("Contact not found")
print(sorted(contacts))


# Explanation
# Check that the contact exists before deleting it. Quoted phone numbers preserve leading
# zeroes.
