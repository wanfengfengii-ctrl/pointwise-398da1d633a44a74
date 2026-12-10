from .image import unpack
from .seal import unseal

PACKET_SIZE = 12

def read(packet):
    if len(packet) != PACKET_SIZE:
        raise ValueError('packet size')
    body = unseal(packet)
    if body[:4] != b'G1\x04\x1a':
        raise ValueError('gate header')
    return unpack(body[4:])
