class Photocell:
    def __init__(self, lanes):
        self.lanes = lanes

    def high(self, tick):
        left = self.lanes.beam(0, tick)
        right = self.lanes.beam(1, tick)
        return left or right
