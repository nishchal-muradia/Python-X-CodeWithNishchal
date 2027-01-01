# Q18. Invert With Duplicate Values
# Question
# Write a program that starts with the given name-to-city dictionary. Build a
# city-to-names dictionary where each value is a list. Print cities alphabetically and
# names within each city in their original order.
# Sample input
# Ria=Udaipur, Dev=Jaipur, Ira=Udaipur
# Sample output
# Jaipur ['Dev']
# Udaipur ['Ria', 'Ira']

cities = {"Ria": "Udaipur", "Dev": "Jaipur", "Ira": "Udaipur"}
residents = {}
for name, city in cities.items():
    if city not in residents:
        residents[city] = []
    residents[city].append(name)
for city in sorted(residents):
    print(city, residents[city])


# Explanation
# Use cities as keys and lists as values so multiple people can share a city.
