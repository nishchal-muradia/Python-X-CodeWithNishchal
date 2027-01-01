# Q1. Create a Note
# Question
# Write a program that reads a file path and a line of note text. Open the file in write
# mode using with. Write the note followed by a newline. If the file already exists,
# replace its contents. Use UTF-8.
# Sample input
# note.txt
# Pack the charger.
# Sample output
# note.txt contains one line: Pack the charger.

path = input()
note = input()
with open(path, "w", encoding="utf-8") as file:
    file.write(note + "\n")


# Explanation
# Write mode creates the file or replaces its contents. with closes the file after
# writing.
