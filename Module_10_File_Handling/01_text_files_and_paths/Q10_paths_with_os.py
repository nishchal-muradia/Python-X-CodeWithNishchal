# Q10. Paths with os
# Question
# Write a program that reads a directory and filename on separate lines. Use
# os.path.join() to combine them and print the final component using os.path.basename().
# Use a relative filename so the directory is retained.
# Sample input
# practice
# notes.txt
# Sample output
# Joined path: practice/notes.txt on POSIX, practice\notes.txt on Windows. Final
# component: notes.txt.

import os

directory = input()
filename = input()
path = os.path.join(directory, filename)
print("Joined path:", path)
print("Final component:", os.path.basename(path))


# Explanation
# os.path.join uses the system's directory separator. basename gives the final component.
