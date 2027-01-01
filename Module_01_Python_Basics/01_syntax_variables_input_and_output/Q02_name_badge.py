# Q2. Name Badge
# Question
# Write a program that reads a full name and a city on separate lines. Print the name and
# city on one line using the format shown. Spaces inside the name should stay.
# Sample input
# Anaya Shah
# Udaipur
# Sample output
# Anaya Shah - Udaipur

name = input()
city = input()
print(f"{name} - {city}")


# Explanation
# Each input call reads the whole line, including spaces inside the name.
