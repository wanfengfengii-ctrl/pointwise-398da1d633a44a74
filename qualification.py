import itertools
import json
import subprocess
import sys
import tracemalloc
import zlib

def receive(source, sink):
    tracemalloc.start()
    from heatgate.furnace import Furnace
    desk = Furnace().desk
    while True:
        packet = source.read(12)
        if not packet:
            break
        desk.feed(packet[:1])
        desk.feed(packet[1:8])
        desk.feed(packet[8:])
        reply = desk.end()
        sink.write(json.dumps(reply) + '\n')
    counts = desk.counters.snapshot()
    peak = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    sink.write(json.dumps(dict(counts=counts, peak_bytes=peak)) + '\n')

def qualify():
    from heatgate.carriers import crossings
    from heatgate.instrument import capture
    groups = list(crossings())
    packets = [capture(group) for group in groups]
    proc = subprocess.run([sys.executable, __file__, '--receive'], input=b''.join(packets),
                          stdout=subprocess.PIPE, check=True)
    lines = proc.stdout.splitlines()
    readings = [json.loads(line) for line in lines[:-1]]
    stats = json.loads(lines[-1])
    images = [int.from_bytes(p[4:8], 'big') for p in packets]
    singles = images[1:65]
    optical_errors = 0
    for group, image in zip(groups, images):
        expected = 0
        for n in group:
            expected |= singles[n]
        optical_errors += image != expected
    mismatches = sum(reply != list(g) for reply, g in zip(readings, groups))
    distinct = len(set(images))
    counts = stats['counts']
    peak = stats['peak_bytes']
    print(f'gates={len(readings)} distinct={distinct} optical_errors={optical_errors} mismatches={mismatches}')
    print(f'cycles={min(counts)}..{max(counts)} peak_bytes={peak}')
    return int(len(readings) != 2081 or distinct != 2081 or optical_errors != 0 or
               mismatches != 0 or counts != [64] * 64 or peak > 1048576)

if __name__ == '__main__':
    if sys.argv[1:] == ['--receive']:
        receive(sys.stdin.buffer, sys.stdout)
    else:
        sys.exit(qualify())
