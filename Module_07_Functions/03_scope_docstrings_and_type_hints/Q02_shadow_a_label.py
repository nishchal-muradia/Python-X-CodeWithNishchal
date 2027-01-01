# Q2. Shadow a Label
# Question
# Write a program that defines a module variable named city with the value Udaipur. Read
# another city name. Assign it to a local variable also named city inside a function,
# print it there, then print the module value from outside.
# Sample input
# Jaipur
# Sample output
# Jaipur
# Udaipur

city = "Udaipur"


def show_city(new_city):
    city = new_city
    print(city)


show_city(input())
print(city)


# Explanation
# The city assigned inside the function belongs to that function. The module variable
# still holds Udaipur.
