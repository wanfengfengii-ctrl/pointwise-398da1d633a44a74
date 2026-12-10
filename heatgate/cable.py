def read_gate(station, source, extent, chunk_size=12):
    """Receive one externally delimited extent from a blocking binary port."""
    if extent < 0 or chunk_size < 1:
        raise ValueError('port extent')
    remaining = extent
    while remaining:
        block = source.read(min(remaining, chunk_size))
        if not block:
            station.slot.overflow = True
            break
        station.feed(block)
        remaining -= len(block)
    return station.end()
