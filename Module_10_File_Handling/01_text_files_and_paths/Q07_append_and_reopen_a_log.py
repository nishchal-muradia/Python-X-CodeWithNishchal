# Q7. Append and Reopen a Log
# Question
# Given a UTF-8 text file with one task per line, append the new task on a new line using
# append mode. The existing file ends with a newline. Reopen the file and print the number
# of nonempty task lines.
# Sample input
# File lines: wash cups, pack bag. New task: buy milk
# Sample output
# Tasks: 3

path = input()
task = input()
with open(path, "a", encoding="utf-8") as file:
    file.write(task + "\n")

count = 0
with open(path, encoding="utf-8") as file:
    for line in file:
        if line.strip():
            count += 1
print("Tasks:", count)


# Explanation
# Append the task first. Reopen the file for reading and count the nonblank lines.
