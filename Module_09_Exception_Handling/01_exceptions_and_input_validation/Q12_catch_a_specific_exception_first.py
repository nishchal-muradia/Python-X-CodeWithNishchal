# Q12. Catch a Specific Exception First
# Question
# Write a program that reads a file path and attempts to open it. Catch FileNotFoundError
# first and print Missing file. Catch other OSError instances in a second handler and
# print Could not open. Print Opened on success.
# Sample input
# absent.txt, which does not exist
# Sample output
# Missing file

filename = input()
try:
    with open(filename, encoding="utf-8"):
        print("Opened")
except FileNotFoundError:
    print("Missing file")
except OSError:
    print("Could not open")


# Explanation
# FileNotFoundError is a kind of OSError, so catch it before the broader exception.
