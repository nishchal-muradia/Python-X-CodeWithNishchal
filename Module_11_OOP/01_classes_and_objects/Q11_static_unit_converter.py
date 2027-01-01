# Q11. Static Unit Converter
# Question
# Write a program with a Distance class and a @staticmethod named metres_to_cm. Call it
# directly through the class using the input integer. Print the returned number of
# centimetres.
# Sample input
# 4
# Sample output
# 400

class Distance:
    @staticmethod
    def metres_to_cm(metres):
        return metres * 100


metres = int(input())
print(Distance.metres_to_cm(metres))


# Explanation
# The static method uses only the value passed into it, so no Distance instance is needed.
