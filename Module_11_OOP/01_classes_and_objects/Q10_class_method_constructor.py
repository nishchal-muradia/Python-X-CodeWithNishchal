# Q10. Class Method Constructor
# Question
# Write a program with a Meeting class that stores an integer hour and minute. Add a
# from_text() class method that creates a meeting from a valid HH:MM string. Read a time
# and print it again with two digits per part.
# Sample input
# 09:05
# Sample output
# 09:05

class Meeting:
    def __init__(self, hour, minute):
        self.hour = hour
        self.minute = minute

    @classmethod
    def from_text(cls, text):
        hour, minute = text.split(":")
        return cls(int(hour), int(minute))


meeting = Meeting.from_text(input())
print(f"{meeting.hour:02d}:{meeting.minute:02d}")


# Explanation
# The class method parses the text and uses cls to build the Meeting. The 02d format pads
# each value with zero when needed.
