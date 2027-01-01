# Q4. Find a File Extension
# Question
# Write a program that reads a filename and uses pathlib.Path to print the last suffix,
# including its leading dot. Print No extension if the suffix is empty. The file need not
# exist.
# Sample input
# notes.backup.txt
# Sample output
# .txt

from pathlib import Path

filename = input()
extension = Path(filename).suffix
if extension:
    print(extension)
else:
    print("No extension")


# Explanation
# Path.suffix returns the last extension or an empty string.
