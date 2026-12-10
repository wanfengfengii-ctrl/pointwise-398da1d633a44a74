from .clock import Exposure

def expose(cell):
    image = 0
    for tick in Exposure():
        if cell.high(tick):
            image |= 1 << tick
    return image
