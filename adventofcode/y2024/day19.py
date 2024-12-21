
from functools import lru_cache

CHECKED = []
def can_make_pattern(towels, pattern, path="", index=0):
    global CHECKED
    if index >= len(pattern):
        return path == pattern

    for towel in towels:
        if towel == pattern[index:index + len(towel)]:
            if not path + towel in CHECKED:
                CHECKED.append(path + towel)
                c = can_make_pattern(towels, pattern, path + towel, index + len(towel))
                if c:
                    return True

    return False


TOWELS = []
@lru_cache(maxsize=None)
def count_patterns(pattern):
    if len(pattern) == 0:
        return 1

    total = 0
    for towel in TOWELS:
        if towel == pattern[:len(towel)]:
            total += count_patterns(pattern[len(towel):])

    return total

def parse_input(data):
    towels = [x for x in data.pop(0).split(", ")]
    data.pop(0)
    return towels, data


def part1(data, test=False) -> str:
    global CHECKED
    result = 0

    towels, patterns = parse_input(data)
    for pattern in patterns:
        CHECKED = []
        if can_make_pattern(towels, pattern):
            result += 1

    return str(result)


def part2(data, test=False) -> str:
    global TOWELS
    result = 0
    TOWELS, patterns = parse_input(data)
    for p in patterns:
        result += count_patterns(p)

    return str(result)
