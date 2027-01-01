# Q20. Grouped Commands
# Question
# Write a program that reads one lowercase word. Match view or show to Display, and quit
# or exit to Closing. Print Unknown for anything else. Use grouped patterns for the paired
# commands.
# Sample input
# show
# Sample output
# Display

command = input()
match command:
    case "view" | "show":
        print("Display")
    case "quit" | "exit":
        print("Closing")
    case _:
        print("Unknown")


# Explanation
# The vertical bar lets either of two literal commands select the same case.
