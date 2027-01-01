# Q2. Same Method, Different Objects
# Question
# Write a program with a Dog and a Cat class whose sound() methods return Bark and Meow.
# Read space-separated dog/cat tokens, create the corresponding objects and loop over
# them, calling the same method on each.
# Sample input
# dog cat dog
# Sample output
# Bark
# Meow
# Bark

class Dog:
    def sound(self):
        return "Bark"


class Cat:
    def sound(self):
        return "Meow"


animals = []
for kind in input().split():
    if kind == "dog":
        animals.append(Dog())
    else:
        animals.append(Cat())

for animal in animals:
    print(animal.sound())


# Explanation
# The loop calls sound on each object. Each class supplies its own response.
