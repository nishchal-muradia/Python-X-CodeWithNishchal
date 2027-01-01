# Q3. One Function, Two Object Types
# Question
# Create EmailNotice and TextNotice classes without a shared base class. Give both a
# message() method. With the given text, the first should return Email followed by the
# text and the second should return SMS followed by the text. Give both objects to the
# same function, which calls their message() methods. Print the two results.
# Sample input
# Meet at five
# Sample output
# Email: Meet at five
# SMS: Meet at five

class EmailNotice:
    def __init__(self, text):
        self.text = text

    def message(self):
        return "Email: " + self.text


class TextNotice:
    def __init__(self, text):
        self.text = text

    def message(self):
        return "SMS: " + self.text


def print_notice(notice):
    print(notice.message())


text = input()
print_notice(EmailNotice(text))
print_notice(TextNotice(text))


# Explanation
# The same function works with either object because both objects provide message().
