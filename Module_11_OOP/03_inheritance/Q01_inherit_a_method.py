# Q1. Inherit a Method
# Question
# Give a Vehicle class a method called start() that returns Started. Create a subclass
# named Scooter with no additional methods. Create a scooter, call its inherited method
# and print the result.
# Sample input
# No input
# Sample output
# Started

class Vehicle:
    def start(self):
        return "Started"


class Scooter(Vehicle):
    pass


scooter = Scooter()
print(scooter.start())


# Explanation
# Scooter inherits start from Vehicle without defining its own method.
