# Q4. Print Queue
# Question
# Use a deque to process commands. add NAME joins at the end; urgent NAME joins at the
# front; serve prints and removes the front name. Print Empty when there is nobody to
# serve. Read a command count and then the commands.
# Sample input
# 3
# add Dev
# urgent Ria
# serve
# Sample output
# Ria

from collections import deque

count = int(input())
queue = deque()
for index in range(count):
    parts = input().split(maxsplit=1)
    action = parts[0]
    if action == "add":
        queue.append(parts[1])
    elif action == "urgent":
        queue.appendleft(parts[1])
    elif action == "serve":
        if queue:
            print(queue.popleft())
        else:
            print("Empty")


# Explanation
# Append regular requests on the right, urgent requests on the left, and serve from the
# left.
