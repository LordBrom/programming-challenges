
import heapq
from aoc import get_neighbors

class Map():
    def __init__(self, data) -> None:
        self.map = []
        self.unique_paths = 0
        self.result = 0
        self.trail_heads = []

        for line in data:
            self.map.append([int(x) for x in line])

        for r in range(len(data)):
            for c in range(len(data[r])):
                if self.map[r][c] == 0:
                    self.trail_heads.append((r, c))


    def count_paths(self, start):
        dist_heap = [(0, start)]
        visited = set()
        result = 0

        while len(dist_heap) > 0:
            dist, current = heapq.heappop(dist_heap)

            if current in visited:
                continue
            visited.add(current)

            if self.map[current[0]][current[1]] == 9:
                result += 1
                continue

            for n in get_neighbors(self.map, current[0], current[1]):
                if self.map[current[0]][current[1]] + 1 == self.map[n[0]][n[1]]:
                    heapq.heappush(dist_heap, (1 + dist, n))

        return result


    def find_paths(self, pos, path=[]):
        path.append(pos)
        if self.map[pos[0]][pos[1]] == 9:
            self.unique_paths += 1
            return

        for n in get_neighbors(self.map, pos[0], pos[1]):
            if self.map[pos[0]][pos[1]] + 1 == self.map[n[0]][n[1]]:
                self.find_paths(n, path.copy())


def part1(data, test=False) -> str:
    result = 0
    map = Map(data)
    for start in map.trail_heads:
        result += map.count_paths(start)
    return str(result)


def part2(data, test=False) -> str:
    map = Map(data)
    for start in map.trail_heads:
        map.find_paths(start)
    return str(map.unique_paths)
