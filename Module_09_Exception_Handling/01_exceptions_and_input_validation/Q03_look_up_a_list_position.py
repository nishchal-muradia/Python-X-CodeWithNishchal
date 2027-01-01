# Q3. Look Up a List Position
# Question
# Write a program that starts with ["red", "blue", "green"] and reads an index. Allow
# valid negative Python indices. Print the selected color, Invalid integer for failed
# conversion, or Index out of range for an invalid position.
# Sample input
# -1
# Sample output
# green

colors = ["red", "blue", "green"]
try:
    index = int(input())
    print(colors[index])
except ValueError:
    print("Invalid integer")
except IndexError:
    print("Index out of range")


# Explanation
# Python handles valid negative positions itself. Catch conversion and indexing errors
# separately.
