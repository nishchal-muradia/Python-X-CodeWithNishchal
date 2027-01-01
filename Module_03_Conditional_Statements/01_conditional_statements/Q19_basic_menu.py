# Q19. Basic Menu
# Question
# Write a program that reads an integer menu choice. Use match to print View for 1, Add
# for 2, Exit for 3, and Invalid choice for anything else.
# Sample input
# 4
# Sample output
# Invalid choice

choice = int(input())
match choice:
    case 1:
        print("View")
    case 2:
        print("Add")
    case 3:
        print("Exit")
    case _:
        print("Invalid choice")


# Explanation
# match selects a case by value. The underscore case handles any unmatched choice.
