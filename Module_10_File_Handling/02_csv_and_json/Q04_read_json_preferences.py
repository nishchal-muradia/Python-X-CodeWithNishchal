# Q4. Read JSON Preferences
# Question
# Write a program that reads a JSON file containing a dictionary. Print the value for
# theme on the first line, defaulting to light if missing. On the second line, print the
# language, defaulting to en.
# Sample input
# JSON: {"theme": "dark"}
# Sample output
# dark
# en

import json

path = input()
with open(path, encoding="utf-8") as file:
    preferences = json.load(file)
print(preferences.get("theme", "light"))
print(preferences.get("language", "en"))


# Explanation
# json.load reads the file into a dictionary. get supplies a default if the key is
# missing.
