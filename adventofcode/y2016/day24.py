from aoc import get_neighbors
import heapq
from sys import maxsize


def find_path(grid, start, points):
    heap = [(0, start)]
    visited = set()
    r = {}

    while heap:
        dist, current = heapq.heappop(heap)
        if current in visited:
            continue
        visited.add(current)

        if current in points and current != start:
            r[points[current]] = dist
        if len(r) == len(points):
            return r

        for n in get_neighbors(grid, current[0], current[1]):
            if grid[n[0]][n[1]]:
                heapq.heappush(heap, (dist + 1, n))
    return r

def follow_path(path_lens, spot = "0", path = [], cur = 0, back_to_zero = False):
    best = maxsize
    path.append(spot)

    if len(path) == len(path_lens):
        if back_to_zero:
            return cur + path_lens[spot]["0"]
        return cur

    for p in path_lens[spot]:
        if p in path:
            continue
        if cur + path_lens[spot][p] > best:
            continue
        check = follow_path(path_lens, p, path.copy(), cur + path_lens[spot][p], back_to_zero)

        best = min(check, best)

    return best

def parse_input(data):
    grid = []
    points = {}
    for r,line in enumerate(data):
        row = []
        for c,n in enumerate(line):
            if n == "#":
                row.append(False)
            elif n == ".":
                row.append(True)
            else:
                row.append(True)
                points[n] = (r, c)
        grid.append(row)

    return grid, points


def part1(data, test=False) -> str:
    grid, points = parse_input(data)
    dist_map = {}
    points_rev = {}
    for p in points:
        points_rev[points[p]] = p

    for p1 in points:
        dist_map[p1] = find_path(grid, points[p1], points_rev)

    result = follow_path(dist_map)

    return str(result)


def part2(data, test=False) -> str:
    grid, points = parse_input(data)
    dist_map = {}
    points_rev = {}
    for p in points:
        points_rev[points[p]] = p

    for p1 in points:
        dist_map[p1] = find_path(grid, points[p1], points_rev)

    result = follow_path(dist_map, "0", [], 0, True)

    return str(result)
