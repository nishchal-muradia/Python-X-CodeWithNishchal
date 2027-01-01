# Q6. Change a List Through a Function
# Question
# Write a program with add_attendee(names, name) that appends a name to the supplied list
# and does not explicitly return a value. Read existing names on one line and one new name
# on the next. Call the function and print the original list after the call and the value
# returned by the function.
# Sample input
# Ira Dev
# Ria
# Sample output
# ['Ira', 'Dev', 'Ria']
# None

def add_attendee(names, name):
    names.append(name)


names = input().split()
name = input()
result = add_attendee(names, name)
print(names)
print(result)


# Explanation
# append updates the same list held by the caller. With no explicit return value the
# function returns None.
