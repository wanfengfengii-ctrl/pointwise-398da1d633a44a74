from zlib import crc32

def seal(body):
    return body + crc32(body).to_bytes(4, 'little')

def unseal(packet):
    if len(packet) < 4:
        raise ValueError('short seal')
    body = packet[:-4]
    if crc32(body) != int.from_bytes(packet[-4:], 'little'):
        raise ValueError('seal mismatch')
    return body
