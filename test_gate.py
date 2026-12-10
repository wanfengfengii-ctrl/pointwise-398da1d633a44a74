import unittest
from io import BytesIO
from heatgate.cable import read_gate
from heatgate.carriers import crossings
from heatgate.furnace import Furnace
from heatgate.image import pack, unpack
from heatgate.instrument import capture
from heatgate.link import deliver
from heatgate.seal import seal
from heatgate.shift import Shift
from heatgate.station import BAD_GATE, Station

class Ordinary(unittest.TestCase):
    def test_cycle_shift(self):
        shift = Shift(2)
        self.assertEqual(shift.through(()), [])
        for n in range(64):
            self.assertEqual(shift.through((n,)), [n])
            self.assertEqual(shift.remaining(n), 1)
        self.assertEqual(shift.through((63, 0)), [0, 63])
        self.assertEqual(shift.remaining(63), 0)

    def test_chronology(self):
        for tick in range(26):
            octets = bytearray(4)
            octets[tick // 8] = 128 >> (tick % 8)
            self.assertEqual(pack(1 << tick), octets)
            self.assertEqual(unpack(octets), 1 << tick)

    def test_slot_boundary(self):
        desk = Station()
        packet = capture((17,))
        for cut in range(13):
            old = desk.counters.snapshot()
            desk.feed(packet[:cut])
            self.assertEqual(desk.counters.snapshot(), old)
            desk.feed(packet[cut:])
            self.assertEqual(desk.counters.snapshot(), old)
            self.assertEqual(desk.end(), [17])
            self.assertEqual(desk.counters.count(17), cut + 1)

    def test_rejected_gate_and_next_crossing(self):
        good = capture((17,))
        body = good[:-4]
        faults = [good[:i] for i in range(12)] + [good + b'x', good[:-1] + bytes([good[-1] ^ 1])]
        for pos, mask in ((0, 1), (2, 4), (3, 2), (7, 1)):
            bad = bytearray(body)
            bad[pos] ^= mask
            faults.append(seal(bytes(bad)))
        desk = Station()
        for bad in faults:
            old = desk.counters.snapshot()
            self.assertEqual(deliver(desk, bad), BAD_GATE)
            self.assertEqual(desk.counters.snapshot(), old)
            self.assertEqual(deliver(desk, good), [17])
            self.assertEqual(desk.counters.count(17), old[17] + 1)

    def test_port_extent(self):
        packet = capture((3,))
        port = BytesIO(packet + packet)
        desk = Station()
        self.assertEqual(read_gate(desk, port, 12, 1), [3])
        self.assertEqual(read_gate(desk, port, 12, 5), [3])

class CrossingIdentity(unittest.TestCase):
    def test_crossed_lanes(self):
        line = Furnace()
        for group in ((0, 9), (1, 8)):
            self.assertEqual(line.pass_gate(group), list(group))
        self.assertEqual([line.cycles(n) for n in (0, 1, 8, 9)], [1, 1, 1, 1])

    def test_impossible_image(self):
        seen = {capture(group)[4:8] for group in crossings()}
        for bits in range(len(seen) + 1):
            image = pack(bits)
            if image not in seen:
                break
        desk = Station()
        self.assertEqual(deliver(desk, seal(b'G1\x04\x1a' + image)), BAD_GATE)
        self.assertEqual(desk.counters.snapshot(), (0,) * 64)
        self.assertEqual(deliver(desk, capture((2,))), [2])

if __name__ == '__main__':
    unittest.main()
