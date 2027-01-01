# Q10. Keep the Backslashes
# Question
# Write a program that stores the exact sample path in a raw string literal and prints it.
# The program only prints text; the path need not exist.
# Sample input
# Fixed path: C:\new\tests\notes.txt
# Sample output
# C:\new\tests\notes.txt

path = r"C:\new\tests\notes.txt"
print(path)


# Explanation
# The r prefix keeps these backslashes as ordinary characters.
