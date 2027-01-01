# Q9. Queue Updates
# Question
# Write a program that starts with the supplied list of names. Read a comma-separated line
# of at least one additional name and add all of them with extend(). Insert Ira at index 1
# using insert(), then use remove() to remove the first occurrence of Dev. Print the final
# list.
# Sample input
# Start: ['Dev', 'Ria']. Additional names: Dev,Meera
# Sample output
# ['Ira', 'Ria', 'Dev', 'Meera']

queue = ["Dev", "Ria"]
queue.extend(input().split(","))
queue.insert(1, "Ira")
queue.remove("Dev")
print(queue)


# Explanation
# extend adds all supplied names. insert places Ira at index 1, and remove deletes the
# first Dev.
