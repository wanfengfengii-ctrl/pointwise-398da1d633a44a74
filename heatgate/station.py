from .counters import Counters
from .identify import identify
from .reader import read
from .slot import Slot

BAD_GATE = 'BAD_GATE'

class Station:
    def __init__(self):
        self.counters = Counters()
        self.slot = Slot()

    def feed(self, chunk):
        self.slot.append(chunk)

    def end(self):
        slot, self.slot = self.slot, Slot()
        try:
            group = identify(read(slot.take()))
        except ValueError:
            return BAD_GATE
        self.counters.credit(group)
        return group
