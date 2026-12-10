from io import BytesIO
from .cable import read_gate
from .furnace import Furnace
from .instrument import capture

def main():
    line = Furnace()
    damaged = capture([1, 8])[:-1]
    reply = read_gate(line.desk, BytesIO(damaged), len(damaged), 3)
    print(f'short gate -> {reply}, credited={sum(line.desk.counters.snapshot())}')
    for group in ([1, 8], [0, 9]):
        reply = line.pass_gate(group, (2, 7, 12))
        print(f'gate {group} -> {reply}, credited={sum(line.desk.counters.snapshot())}')
    print('cycles 0,1,8,9 ->', [line.cycles(n) for n in (0, 1, 8, 9)])

if __name__ == '__main__':
    main()
