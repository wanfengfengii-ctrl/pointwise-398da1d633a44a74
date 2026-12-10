def fragments(packet, cuts=()):
    start = 0
    for stop in cuts:
        if not start <= stop <= len(packet):
            raise ValueError('fragment offset')
        yield packet[start:stop]
        start = stop
    yield packet[start:]

def deliver(station, packet, cuts=()):
    for chunk in fragments(packet, cuts):
        station.feed(chunk)
    return station.end()
