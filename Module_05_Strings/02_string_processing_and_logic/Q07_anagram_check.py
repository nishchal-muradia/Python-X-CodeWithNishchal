# Q7. Anagram Check
# Question
# Write a program that reads two lines with English letters and spaces. Ignoring letter
# case and spaces, print Yes if they contain the same letters with the same frequencies.
# Otherwise print No.
# Sample input
# Dormitory
# Dirty room
# Sample output
# Yes

first = input().replace(" ", "").lower()
second = input().replace(" ", "").lower()
if sorted(first) == sorted(second):
    print("Yes")
else:
    print("No")


# Explanation
# Remove spaces, lowercase both lines, and sort the letters. The sorted lists match only
# if the counts match.
