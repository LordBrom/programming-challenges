
def mark_stone(stone):
    if stone == 0:
        return [1]

    str_stone = str(stone)
    if len(str_stone) % 2 == 0:
        return [int(str_stone[:len(str_stone) // 2]), int(str_stone[len(str_stone) // 2:])]

    return [stone * 2024]


def blink(stones, steps = 1):
    print("blink", stones)
    for _ in range(steps):
        new_stones = []
        for i,stone in enumerate(stones):
            marked_stones = mark_stone(stone)
            new_stones.append(marked_stones[0])
            if len(marked_stones) > 1:
                new_stones.append(marked_stones[1])
        stones = new_stones.copy()
    return stones


def part1(data, test=False) -> str:
    result = 0
    stones = [int(x) for x in data[0].split(" ")]
    return str(len(blink(stones, 25)))


def part2(data, test=False) -> str:
    result = 0
    stones = [int(x) for x in data[0].split(" ")]
    return str(len(blink_stone(2, 2, 75)))
