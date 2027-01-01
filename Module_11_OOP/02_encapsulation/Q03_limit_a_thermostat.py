# Q3. Limit a Thermostat
# Question
# Write a program with a Thermostat class. Start at 22 degrees and expose the setting
# through a read-only property. Implement set_temperature(value) that updates the setting
# only when it is from 16 through 30. Print the final setting after one attempted update.
# Sample input
# 34
# Sample output
# 22

class Thermostat:
    def __init__(self):
        self._temperature = 22

    @property
    def temperature(self):
        return self._temperature

    def set_temperature(self, value):
        if 16 <= value <= 30:
            self._temperature = value


thermostat = Thermostat()
thermostat.set_temperature(int(input()))
print(thermostat.temperature)


# Explanation
# The update method checks the allowed range before changing the stored temperature.
