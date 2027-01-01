# Q3. Add One Item
# Question
# Start with the set shown. Read a color, add it with add(), and print the resulting set
# as a sorted list. Try entering an item already in the set.
# Sample input
# Set: {'red', 'blue'}. Input: red
# Sample output
# ['blue', 'red']

colors = {"red", "blue"}
colors.add(input())
print(sorted(colors))


# Explanation
# Adding an item already in a set leaves the set as it was.
