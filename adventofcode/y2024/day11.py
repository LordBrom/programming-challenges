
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
STEPS = 25

#@lru_cache(maxsize=None)
def blink_stone_count(stone, step = 0, path = []):
    print(stone, step)
    input()
    global STONE_MAP
    global STEPS
    if step >= STEPS:
        return 1

    if stone in STONE_MAP and len(STONE_MAP[stone]) > step:
        return STONE_MAP[stone][step]

    if not stone in STONE_MAP:
        STONE_MAP[stone] = [1]

    while len(STONE_MAP[stone]) < step + 1:
        STONE_MAP[stone].append([])

    marked_stones = mark_stone(stone)
    #STONE_MAP[stone].append(marked_stones)

    r = 0
    for n_stone in marked_stones:
        new_path = path.copy()
        new_path.append(stone)
        r += blink_stone(n_stone, step + 1, new_path)

    for p in new_path:
        STONE_MAP[p][step].append(r)

    return r


def blink_stone(stone, step = 0, path = []):
    global STONE_MAP
    global STEPS
    if step >= STEPS:
        return [stone]

    if stone in STONE_MAP and len(STONE_MAP[stone]) > STEPS - step:
        return STONE_MAP[stone][STEPS - step]

    if not stone in STONE_MAP:
        STONE_MAP[stone] = [[stone]]

    while len(STONE_MAP[stone]) <= STEPS:
        STONE_MAP[stone].append([])

    marked_stones = mark_stone(stone)

    new_path = path.copy()
    new_path.append(stone)
    for i,p in enumerate(reversed(new_path)):
        STONE_MAP[p][i + 1] += marked_stones
    #if 17 in new_path:
    #    print(stone, step)
    #    print(new_path)
    #    print(STONE_MAP[17])
    #    input()


    r = []
    for n_stone in marked_stones:
        r = r + blink_stone(n_stone, step + 1, new_path)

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
        result += len(blink_stone(stone))
    #print(STONE_MAP[125][5] + STONE_MAP[17][5])
    #print( STONE_MAP[17])
    #print( STONE_MAP[125])
    #print(STONE_MAP)
    return str(result)


#1036288 7 2 20 24 4048 1 4048 8096 28 67 60 32
#1036288 7 2 20 24 4048        8096 28 67 60 32
