# Q3. Check Tuple Membership
# Question
# Given the tuple shown, read a city name and use in to print whether it appears in the
# tuple. Match the spelling exactly.
# Sample input
# Tuple: ('Udaipur', 'Jaipur', 'Kota'). Query: Jaipur
# Sample output
# True

cities = ("Udaipur", "Jaipur", "Kota")
city = input()
print(city in cities)


# Explanation
# in checks whether the input city exactly matches an item.
