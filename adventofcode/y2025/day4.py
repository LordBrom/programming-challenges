
from aoc import get_neighbors

def get_removable(data):
    removable = []
    for y,_ in enumerate(data):
        for x,_ in enumerate(data[y]):
            if data[y][x] != "@":
                continue
            count = 0
            for n in get_neighbors(data, x, y, diagonal=True):
                if data[n[1]][n[0]] == "@":
                    count += 1
            if count < 4:
                removable.append([y,x])
    return removable


def part1(data, test=False) -> str:
    result = len(get_removable(data))
    return str(result)


def part2(data, test=False) -> str:
    result = 0
    grid = [[n for n in r] for r in data]

    removable = get_removable(grid)
    while len(removable) != 0:
        result += len(removable)
        for r in removable:
            grid[r[0]][r[1]] = "."
        removable = get_removable(grid)
    return str(result)
