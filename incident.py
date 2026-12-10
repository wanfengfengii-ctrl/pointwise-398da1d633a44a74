from heatgate.instrument import capture
from heatgate.link import deliver
from heatgate.station import Station

def main():
    desk = Station()
    actual = []
    for group in ([0, 9], [1, 8]):
        packet = capture(group)
        reply = deliver(desk, packet, (1, 3, 8))
        actual.append(reply)
        print(f'carriers={group} image={packet[4:8].hex()} reply={reply}')
    counts = [desk.counters.count(n) for n in (0, 1, 8, 9)]
    print('cycles 0,1,8,9 ->', counts)
    if actual != [[0, 9], [1, 8]] or counts != [1, 1, 1, 1]:
        print('GATE_WRONG_CARRIERS')
        return 1
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
