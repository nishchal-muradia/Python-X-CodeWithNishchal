# Q3. Reuse a Constructor
# Question
# Give Device a constructor that stores a name. Create a Phone subclass that calls
# super().__init__() and stores a second attribute, model. Read both values and print them
# on separate lines.
# Sample input
# Pixel
# 9
# Sample output
# Pixel
# 9

class Device:
    def __init__(self, name):
        self.name = name


class Phone(Device):
    def __init__(self, name, model):
        super().__init__(name)
        self.model = model


name = input()
model = input()
phone = Phone(name, model)
print(phone.name)
print(phone.model)


# Explanation
# Let Device set the name and let Phone set its additional model attribute.
