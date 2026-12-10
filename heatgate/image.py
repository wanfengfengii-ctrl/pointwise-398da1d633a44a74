from .clock import TICKS

def pack(image):
    if not 0 <= image < 1 << TICKS:
        raise ValueError('image range')
    octets = bytearray(4)
    for tick in range(TICKS):
        if image & (1 << tick):
            octets[tick // 8] |= 128 >> (tick % 8)
    return bytes(octets)

def unpack(octets):
    if len(octets) != 4 or octets[-1] & 63:
        raise ValueError('image padding or length')
    image = 0
    for tick in range(TICKS):
        if octets[tick // 8] & (128 >> (tick % 8)):
            image |= 1 << tick
    return image
