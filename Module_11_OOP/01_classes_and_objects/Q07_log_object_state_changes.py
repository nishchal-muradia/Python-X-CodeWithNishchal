# Q7. Log Object State Changes
# Question
# Write a program with a Lamp class whose instances begin turned off. Give it a toggle()
# method. Create two lamps and read a line of commands, each 1 or 2, toggling the matching
# lamp. Print the two final states in order as On or Off.
# Sample input
# 1 2 1 1
# Sample output
# On On

class Lamp:
    def __init__(self):
        self.is_on = False

    def toggle(self):
        self.is_on = not self.is_on


first = Lamp()
second = Lamp()
for command in input().split():
    if command == "1":
        first.toggle()
    else:
        second.toggle()

first_state = "On" if first.is_on else "Off"
second_state = "On" if second.is_on else "Off"
print(first_state, second_state)


# Explanation
# Each toggle flips that lamp's Boolean state. Translate the final states into On or Off.
