# Q2. Group Learners by City
# Question
# Write a program that reads a count and then that many lines of one city and one learner
# name. Use defaultdict(list) to group by city. Print cities alphabetically and keep names
# in input order.
# Sample input
# 3
# Jaipur Ria
# Udaipur Ira
# Jaipur Dev
# Sample output
# Jaipur ['Ria', 'Dev']
# Udaipur ['Ira']

from collections import defaultdict

count = int(input())
learners = defaultdict(list)
for index in range(count):
    city, name = input().split()
    learners[city].append(name)
for city in sorted(learners):
    print(city, learners[city])


# Explanation
# defaultdict starts an empty list when it first sees a city.
