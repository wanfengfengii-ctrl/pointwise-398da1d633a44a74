from .instrument import capture
from .link import deliver
from .station import Station

class Furnace:
    def __init__(self):
        self.desk = Station()

    def pass_gate(self, numbers, cuts=()):
        return deliver(self.desk, capture(numbers), cuts)

    def cycles(self, number):
        return self.desk.counters.count(number)
