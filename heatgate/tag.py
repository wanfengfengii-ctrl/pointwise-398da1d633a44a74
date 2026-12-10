from .burner import program
from .clock import TICKS

class Tag:
    def __init__(self, number):
        self.lamps = program(number)
        if not 0 <= self.lamps < 1 << TICKS:
            raise ValueError('program exceeds exposure')

    def light(self, tick):
        if not 0 <= tick < TICKS:
            return False
        return bool(self.lamps & (1 << tick))
