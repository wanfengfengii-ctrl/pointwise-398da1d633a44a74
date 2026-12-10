from .furnace import Furnace

class Shift:
    def __init__(self, target):
        if target < 1:
            raise ValueError('cycle target')
        self.target = target
        self.line = Furnace()

    def through(self, numbers):
        return self.line.pass_gate(numbers)

    def remaining(self, number):
        return max(0, self.target - self.line.cycles(number))
