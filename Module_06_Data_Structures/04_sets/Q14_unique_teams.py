# Q14. Unique Teams
# Question
# Write a program that reads a positive row count followed by that many space-separated
# team rosters. Convert each roster to a frozenset and count distinct teams, regardless of
# name order. Names are single words.
# Sample input
# 3
# Ira Dev
# Dev Ira
# Ira Asha
# Sample output
# 2

count = int(input())
teams = set()
for index in range(count):
    roster = frozenset(input().split())
    teams.add(roster)
print(len(teams))


# Explanation
# A frozenset ignores item order and can itself be stored in a set.
