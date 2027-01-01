# Q4. Compare Two Shipping Choices
# Question
# Give StandardShipping and ExpressShipping a cost(weight) method. Standard costs 20 and
# express costs 40 rupees per kilogram. Read a positive integer weight and call the same
# method on both objects in a loop. Print both costs.
# Sample input
# 3
# Sample output
# Standard: 60
# Express: 120

class StandardShipping:
    def cost(self, weight):
        return weight * 20


class ExpressShipping:
    def cost(self, weight):
        return weight * 40


weight = int(input())
options = [("Standard", StandardShipping()), ("Express", ExpressShipping())]
for label, option in options:
    print(f"{label}: {option.cost(weight)}")


# Explanation
# The loop asks each service for its cost. Each service applies its own rate.
