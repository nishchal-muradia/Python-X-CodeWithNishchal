# Q2. Default Greeting
# Question
# Define greet(name, prefix='Hello'). Read a name and prefix on separate lines. Print
# greetings using the default and then the supplied prefix as a keyword argument.
# Sample input
# Meera
# Welcome
# Sample output
# Hello, Meera!
# Welcome, Meera!

def greet(name, prefix="Hello"):
    return f"{prefix}, {name}!"


name = input()
prefix = input()
print(greet(name))
print(greet(name, prefix=prefix))


# Explanation
# Omitting prefix uses Hello. Passing prefix by name replaces the default for that call.
