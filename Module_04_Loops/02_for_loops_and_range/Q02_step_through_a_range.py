# Q2. Step Through a Range
# Question
# Write a program that reads start, stop and a positive step. Use range(start, stop, step)
# and print the values separated by spaces. Print an empty line if the range contains no
# values.
# Sample input
# 2 12 3
# Sample output
# 2 5 8 11

start_text, stop_text, step_text = input().split()
start = int(start_text)
stop = int(stop_text)
step = int(step_text)
values = []
for number in range(start, stop, step):
    values.append(str(number))
print(" ".join(values))


# Explanation
# range starts at start and adds step until it reaches or passes stop.
