import heapq
from aoc import get_neighbors


def print_grid(grid, visited):
    for y,row in enumerate(grid):
        row_str = ""
        for x,node in enumerate(row):
            if (y, x) in visited:
                row_str += "O"
            elif node:
                row_str += "."
            else:
                row_str += "#"
        print(row_str)

def walk_grid(grid, start, steps = 64):
    queue = [(0, start)]
    visited = set()

    while len(queue):
        dist, current = heapq.heappop(queue)

        if dist > steps:
            break

        if current in visited:
            continue
        visited.add(current)

        for n in get_neighbors(grid, current[1], current[0]):
            nx, ny = n

            if grid[ny][nx]:
                heapq.heappush(queue, (dist + 1, (ny, nx)))

    return visited

def parse_input(data):
    grid = []
    start = None
    for y,row in enumerate(data):
        grid_row = []
        for x,node in enumerate(row):
            if node == "S":
                start = (y, x)
            grid_row.append(node != "#")
        grid.append(grid_row)
    return grid, start

def part1(data, test=False) -> str:
    grid, start = parse_input(data)
    steps = 64
    if test:
        steps = 6

    sy, sx = start
    temp = []
    result = 0

    walkable = walk_grid(grid, start, steps)
    for y,x in walkable:
        if x % 2 == sx % 2 and y % 2 == sy % 2:
            temp.append((y, x))
            result += 1
        if x % 2 != sx % 2 and y % 2 != sy % 2:
            temp.append((y, x))
            result += 1

    return str(result)


def part2(data, test=False) -> str:
    grid, start = parse_input(data)
    steps = 26501365
    result = 0
    current = {start}
    factors = [0, 0, 0]
    next_factor = 0

    for count in range(1, 1000):
        npos = set()

        for y, x in current:
            for dir in [(1, 0),(0, 1), (-1, 0) ,(0, -1)]:
                ny, nx = y + dir[0], x + dir[1]
                if grid[ny % len(grid)][nx % len(grid[0])]:
                    npos.add((ny, nx))

        current = npos
        if count % len(grid) == steps % len(grid):
            factors[next_factor] = len(current)
            next_factor += 1
            if next_factor == 3:
                d0 = factors[0]
                d1 = factors[1] - factors[0]
                d2 = factors[2] - 2 * factors[1] + factors[0]
                result = d0 + d1 * (steps // len(grid)) + d2 * ((steps // len(grid)) * ((steps // len(grid)) - 1) // 2)
                break

    return str(result)
