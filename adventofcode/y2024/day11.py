
from functools import lru_cache

def mark_stone(stone):
    if stone == 0:
        return [1]

    str_stone = str(stone)
    if len(str_stone) % 2 == 0:
        return [int(str_stone[:len(str_stone) // 2]), int(str_stone[len(str_stone) // 2:])]

    return [stone * 2024]


def blink(stones, steps = 1):
    for _ in range(steps):
        new_stones = []
        for i,stone in enumerate(stones):
            marked_stones = mark_stone(stone)
            new_stones.append(marked_stones[0])
            if len(marked_stones) > 1:
                new_stones.append(marked_stones[1])
        stones = new_stones.copy()
    return stones


STONE_MAP = {}


@lru_cache(maxsize=1000)
def blink_stone(stone, steps, step = 0):
    #global STONE_MAP
    if step >= steps:
        return [stone]

    #global STONE_MAP
    #if stone in STONE_MAP and len(STONE_MAP[stone]) > steps:
    #    return STONE_MAP[stone][steps]

    #if not stone in STONE_MAP:
    #    STONE_MAP[stone] = [[stone]]

    marked_stones = mark_stone(stone)
    r = []
    for n_stone in marked_stones:
        r = r + blink_stone(n_stone, steps, step + 1)
    #STONE_MAP[stone].append(r)
    #print(STONE_MAP)
    #input()
    return r



def part1(data, test=False) -> str:
    result = 0
    stones = [int(x) for x in data[0].split(" ")]
    return str(len(blink(stones, 25)))


def part2(data, test=False) -> str:
    result = 0
    stones = [int(x) for x in data[0].split(" ")]
    global STONE_MAP
    for stone in stones:
        result += len(blink_stone(stone, 25))
    return str(result)
