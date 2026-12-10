from .reader import PACKET_SIZE

class Slot:
    def __init__(self):
        self.data = bytearray()
        self.overflow = False

    def append(self, chunk):
        if self.overflow:
            return
        if len(chunk) > PACKET_SIZE - len(self.data):
            self.overflow = True
        else:
            self.data.extend(chunk)

    def take(self):
        if self.overflow:
            raise ValueError('overlong gate')
        return bytes(self.data)
