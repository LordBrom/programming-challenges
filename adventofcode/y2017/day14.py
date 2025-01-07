from aoc import hexToBin, get_neighbors
from .day10 import HashString
import heapq

def fill_area(grid, start, i):
    area = [(0, start)]
    visited = set()

    while area:
        dist, current = heapq.heappop(area)

        if current in visited:
            continue

        grid[current[0]][current[1]] = i

        for n in get_neighbors(grid, pos = current):
            if grid[n[0]][n[1]] == 0:
                heapq.heappush(area, (dist + 1, n))

    return grid


def part1(data, test=False) -> str:
    result = 0

    for i in range(128):
        inp = data[0] + "-" + str(i)
        hashString = HashString(inp)
        hashString.doTwists()
        hash = hashString.final_hash()
        for h in hash:
            b = hexToBin(h, 4)
            result += sum(int(x) for x in b)
    return str(result)


def part2(data, test=False) -> str:
    grid = []
    result = 0

    for i in range(128):
        row = []
        inp = data[0] + "-" + str(i)
        hashString = HashString(inp)
        hashString.doTwists()
        hash = hashString.final_hash()
        for h in hash:
            b = hexToBin(h, 4)
            for bit in b:
                if bit == "1":
                    row.append(0)
                else:
                    row.append("x")

        grid.append(row)


    for r in range(128):
        for c in range(128):
            if grid[r][c] == 0:
                result += 1
                grid = fill_area(grid, (r, c), result)


    return str(result)
