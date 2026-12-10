from .carriers import manifest
from .tag import Tag

class Lanes:
    def __init__(self, numbers):
        self.tags = tuple(Tag(n) for n in manifest(numbers))

    def beam(self, lane, tick):
        if not 0 <= lane < 2:
            raise ValueError('lane')
        return lane < len(self.tags) and self.tags[lane].light(tick)
