# Q13. Stop Duplicate Registration
# Question
# Write a program that reads one line of space-separated case-sensitive usernames. Use a
# set to detect a repeated username immediately. For each name print Added or Already
# registered followed by the name.
# Sample input
# ira dev ira
# Sample output
# Added ira
# Added dev
# Already registered ira

names = input().split()
registered = set()
for name in names:
    if name in registered:
        print("Already registered", name)
    else:
        registered.add(name)
        print("Added", name)


# Explanation
# Check the set before adding each name so repeated names get the correct message.
