# Q4. Use an Abstract Report Method
# Question
# Write a program with an abstract Report class that declares summary(). Implement it in a
# ScoreReport subclass that accepts two integer scores and returns their average.
# Instantiate the subclass and print the summary with one decimal place.
# Sample input
# 81 84
# Sample output
# 82.5

from abc import ABC, abstractmethod


class Report(ABC):
    @abstractmethod
    def summary(self):
        pass


class ScoreReport(Report):
    def __init__(self, first, second):
        self.first = first
        self.second = second

    def summary(self):
        return (self.first + self.second) / 2


first, second = map(int, input().split())
report = ScoreReport(first, second)
print(f"{report.summary():.1f}")


# Explanation
# Report declares the method and ScoreReport implements it with the average of two scores.
