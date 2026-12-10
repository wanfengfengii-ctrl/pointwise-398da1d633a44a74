TICKS = 26

class Exposure:
    def __init__(self):
        self.elapsed = 0

    def __iter__(self):
        while self.elapsed < TICKS:
            tick = self.elapsed
            self.elapsed += 1
            yield tick
