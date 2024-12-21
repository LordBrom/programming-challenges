
from aoc import get_neighbors
import heapq

def find_path(grid, start, end, bad_spots):
    dist_heap = [(0, start)]
    visited = set()

    while len(dist_heap) > 0:
        dist, current = heapq.heappop(dist_heap)

        if current in visited:
            continue
        visited.add(current)

        if current == end:
            return dist, True

        for n in get_neighbors(grid, current[0], current[1]):
            if not n in bad_spots:
                heapq.heappush(dist_heap, (1 + dist, n))

    return 0, False

def parse_input(data, size, limit):
    points = []
    for i,line in enumerate(data):
        if i == limit:
            break
        l_s = line.split(",")
        points.append((int(l_s[1]), int(l_s[0])))

    grid = []
    for _ in range(size):
        grid.append(['.' for _ in range(size)])

    return grid, points


def part1(data, test=False) -> str:
    grid_size = 71
    limit = 1024
    if test:
        grid_size = 7
        limit = 12

    grid, points = parse_input(data, grid_size, limit)

    return str(find_path(grid, (0, 0), (grid_size - 1, grid_size - 1), points)[0])


def part2(data, test=False) -> str:
    grid_size = 71
    if test:
        grid_size = 7

    grid, points = parse_input(data, grid_size, -1)

    while not find_path(grid, (0, 0), (grid_size - 1, grid_size - 1), points)[1]:
        l_s = points.pop()

    return str(l_s[1]) + "," + str(l_s[0])
