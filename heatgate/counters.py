from .carriers import CAPACITY, check_number

class Counters:
    def __init__(self):
        self.values = [0] * CAPACITY

    def credit(self, group):
        for number in group:
            self.values[number] += 1

    def count(self, number):
        return self.values[check_number(number)]

    def snapshot(self):
        return tuple(self.values)
