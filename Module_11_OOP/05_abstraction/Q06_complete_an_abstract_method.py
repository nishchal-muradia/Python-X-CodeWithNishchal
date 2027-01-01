# Q6. Complete an Abstract Method
# Question
# Define an abstract Notifier with a method send(message). Create an EmailNotifier
# subclass without implementing it. Try to create the subclass and print the exception
# type. Then implement send() to return Sent followed by the message. Instantiate the
# corrected class and print the result.
# Sample input
# Hello
# Sample output
# TypeError
# Sent: Hello

from abc import ABC, abstractmethod


class Notifier(ABC):
    @abstractmethod
    def send(self, message):
        pass


class EmailNotifier(Notifier):
    pass


try:
    EmailNotifier()
except TypeError as error:
    print(type(error).__name__)


class EmailNotifier(Notifier):
    def send(self, message):
        return "Sent: " + message


message = input()
notifier = EmailNotifier()
print(notifier.send(message))


# Explanation
# A subclass missing the required method cannot be instantiated. The second definition
# supplies send, so it can be used.
