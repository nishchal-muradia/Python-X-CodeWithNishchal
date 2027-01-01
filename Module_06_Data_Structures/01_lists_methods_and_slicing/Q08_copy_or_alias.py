# Q8. Copy or Alias?
# Question
# Write a program that starts with the list shown. Assign it to a second name and make a
# separate shallow copy under a third name. Append 30 through the second name. Print the
# original and then the copy.
# Sample input
# Fixed list: [10, 20]
# Sample output
# [10, 20, 30]
# [10, 20]

original = [10, 20]
alias = original
separate = original.copy()
alias.append(30)
print(original)
print(separate)


# Explanation
# Assignment gives the original list a second name. copy() creates a different list.
