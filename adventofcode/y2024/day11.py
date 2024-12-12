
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
def blink_stone(stone, steps):
    global STONE_MAP
    if stone in STONE_MAP and steps in STONE_MAP[stone]:
        return STONE_MAP[stone][steps]

    if not stone in STONE_MAP:
        STONE_MAP[stone] = {}

    marked_stone = mark_stone(stone)
    if steps == 1:
        STONE_MAP[stone][steps] = len(marked_stone)
        return len(marked_stone)
    r = 0
    for n_stone in marked_stone:
        r += blink_stone(n_stone, steps - 1)

    STONE_MAP[stone][steps] = r
    return r


def part1(data, test=False) -> str:
    stones = [int(x) for x in data[0].split(" ")]
    return str(len(blink(stones, 25)))


def part2(data, test=False) -> str:
    result = 0
    stones = [int(x) for x in data[0].split(" ")]
    for stone in stones:
        result += blink_stone(stone, 75)
    return str(result)

