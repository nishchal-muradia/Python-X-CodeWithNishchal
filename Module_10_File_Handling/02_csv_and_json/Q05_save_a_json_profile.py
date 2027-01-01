# Q5. Save a JSON Profile
# Question
# Write a program that reads an output filename, a name and an integer age on separate
# lines. Write a JSON object containing keys name and age. Save age as a number.
# Sample input
# profile.json
# Anaya
# 19
# Sample output
# profile.json stores {"name": "Anaya", "age": 19}.

import json

path = input()
name = input()
age = int(input())
profile = {"name": name, "age": age}
with open(path, "w", encoding="utf-8") as file:
    json.dump(profile, file)


# Explanation
# Convert the age to an integer before writing the dictionary as JSON.
