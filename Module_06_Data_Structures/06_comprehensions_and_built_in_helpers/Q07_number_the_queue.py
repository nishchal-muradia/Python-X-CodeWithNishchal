# Q7. Number the Queue
# Question
# Write a program that reads a line of space-separated names and uses enumerate() starting
# at 1 to print the queue.
# Sample input
# Ira Dev Meera
# Sample output
# 1. Ira
# 2. Dev
# 3. Meera

names = input().split()
for position, name in enumerate(names, start=1):
    print(f"{position}. {name}")


# Explanation
# enumerate supplies the name and its position, with numbering starting at 1.
