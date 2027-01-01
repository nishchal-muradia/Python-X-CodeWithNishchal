# Q4. First-Letter Set
# Question
# Write a program that reads space-separated English words. Use a set comprehension to
# collect each first letter in lowercase. Print the unique letters as a sorted list.
# Sample input
# Apple apricot Mango melon Blueberry
# Sample output
# ['a', 'b', 'm']

words = input().split()
initials = {word[0].lower() for word in words}
print(sorted(initials))


# Explanation
# The set comprehension collects unique lowercase initials. sorted() returns them as a
# list.
