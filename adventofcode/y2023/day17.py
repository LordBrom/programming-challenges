from aoc import get_neighbors, Directions as D
import heapq

class Tile:
    def __init__(self, loss, y, x, dir, steps) -> None:
        self.loss = loss
        self.y = y
        self.x = x
        self.dir = dir
        self.steps = steps

    def __eq__(self, __o: object) -> bool:
        return (
            isinstance(__o, Tile)
            and self.x == __o.x
            and self.y == __o.y
            and self.dir == __o.dir
            and self.steps == __o.steps
        )

    def __hash__(self):
        return hash((self.x, self.y, self.dir, self.steps))

    def __lt__(self, __o: "Tile"):
        return (self.loss, self.steps) < (__o.loss, __o.steps)

def dijkstra(grid, max_steps = 3, min_steps = 1):

    end = (len(grid) - 1, len(grid[0]) - 1)
    dist_heap = [Tile(0, 0, 0, D.SOUTH, 0), Tile(0, 0, 0, D.EAST, 0)]
    visited = set()

    while True:
        current = heapq.heappop(dist_heap)
        loss, y, x, dir, steps = current.loss, current.y, current.x, current.dir, current.steps

        if current in visited:
            continue
        visited.add(current)

        if (y, x) == end:
            return loss

        neighbors = get_neighbors(grid, x, y)

        if dir == D.NORTH:
            forward = (y - 1, x)
            left = (y, x - 1)
            right = (y, x + 1)

        elif dir == D.SOUTH:
            forward = (y + 1, x)
            left = (y, x + 1)
            right = (y, x - 1)

        elif dir == D.EAST:
            forward = (y, x + 1)
            left = (y - 1, x)
            right = (y + 1, x)

        elif dir == D.WEST:
            forward = (y, x - 1)
            left = (y + 1, x)
            right = (y - 1, x)

        if steps < max_steps and (forward[1], forward[0]) in neighbors:
            ny, nx = forward
            heapq.heappush(dist_heap, Tile(grid[ny][nx] + loss, ny, nx, dir, steps + 1))

        if steps >= min_steps and (left[1], left[0]) in neighbors:
            ny, nx = left
            heapq.heappush(dist_heap, Tile(grid[ny][nx] + loss, ny, nx, D.turn_left(dir), 1))

        if steps >= min_steps and (right[1], right[0]) in neighbors:
            ny, nx = right
            heapq.heappush(dist_heap, Tile(grid[ny][nx] + loss, ny, nx, D.turn_right(dir), 1))


def part1(data, test=False) -> str:
    city_blocks = []
    for row in data:
        city_blocks.append([int(x) for x in row])

    return str(dijkstra(city_blocks))


def part2(data, test=False) -> str:
    city_blocks = []
    for row in data:
        city_blocks.append([int(x) for x in row])

    return str(dijkstra(city_blocks, 10, 4))
