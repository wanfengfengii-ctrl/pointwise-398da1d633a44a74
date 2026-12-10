from .lanes import Lanes
from .optics import Photocell
from .probe import expose
from .transmitter import transmit

def capture(numbers):
    cell = Photocell(Lanes(numbers))
    return transmit(expose(cell))
