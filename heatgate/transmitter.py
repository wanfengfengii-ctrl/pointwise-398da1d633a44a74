from .image import pack
from .seal import seal

def transmit(image):
    return seal(b'G1' + bytes((4, 26)) + pack(image))
