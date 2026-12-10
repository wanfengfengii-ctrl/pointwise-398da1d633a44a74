from itertools import combinations

CAPACITY = 64

def check_number(number):
    if type(number) is not int or not 0 <= number < CAPACITY:
        raise ValueError('carrier number')
    return number

def manifest(numbers):
    group = tuple(check_number(n) for n in numbers)
    if len(group) > 2 or len(set(group)) != len(group):
        raise ValueError('invalid crossing')
    return group

def crossings():
    yield ()
    for size in (1, 2):
        yield from combinations(range(CAPACITY), size)
