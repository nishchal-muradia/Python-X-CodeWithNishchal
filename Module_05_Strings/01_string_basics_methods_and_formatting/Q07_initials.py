# Q7. Initials
# Question
# Write a program that reads a name with one or more words. Print each initial in
# uppercase followed by a period, without spaces between initials.
# Sample input
# ria singh patel
# Sample output
# R.S.P.

names = input().split()
initials = ""
for name in names:
    initials += name[0].upper() + "."
print(initials)


# Explanation
# Take the first letter of each word, uppercase it and add a period.
