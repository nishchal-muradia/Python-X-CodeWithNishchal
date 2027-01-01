# Q8. Find or Report Missing
# Question
# Write a program that reads a line and a nonempty case-sensitive search term. Use find()
# to print the zero-based starting position of its first occurrence, or Not found if the
# term is absent.
# Sample input
# summer stories
# stories
# Sample output
# 7

text = input()
term = input()
position = text.find(term)
if position == -1:
    print("Not found")
else:
    print(position)


# Explanation
# find returns -1 when the term does not appear.
