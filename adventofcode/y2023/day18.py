
from aoc import get_neighbors
from sys import maxsize

class Tile():
    def __init__(self, y, x, hole = None) -> None:
        self.y = y
        self.x = x
        self.hole = hole
        self.outside = None

def flood_fill(grid, start):
    visited = set()
    outside_tiles = set()

    queue = [start]

    while len(queue):
        current = queue.pop(0)
        if current in visited:
            continue
        visited.add(current)

        y, x = current
        neighbors = get_neighbors(grid, x, y)

        for nx,ny in neighbors:
            if not grid[ny][nx].hole and grid[ny][nx].outside == None:
                grid[ny][nx].outside = True

                queue.append((ny, nx))

    return outside_tiles

def print_grid(grid):
    for row in grid:
        row_str = ""
        for tile in row:
            if tile.hole:
                row_str += "#"
            else:
                if tile.outside == None:
                    row_str += "."
                elif tile.outside:
                    row_str += " "
        print(row_str)

def build_grid(holes, size, offset):
    result = []
    for y in range(size[0]):
        row = []
        for x in range(size[1]):
            row.append(Tile(y, x, (y + offset[0], x + offset[1]) in holes))
        result.append(row)
    return result


def part1(data, test=False) -> str:
    current_pos = (0, 0)
    holes = set()

    for line in data:
        direction, length, _ = line.split(" ")

        for _ in range(int(length)):
            if direction == "U":
                current_pos = (current_pos[0] - 1, current_pos[1])
            elif direction == "R":
                current_pos = (current_pos[0], current_pos[1] + 1)
            elif direction == "D":
                current_pos = (current_pos[0] + 1, current_pos[1])
            elif direction == "L":
                current_pos = (current_pos[0], current_pos[1] - 1)

            holes.add(current_pos)

    min_x = maxsize
    min_y = maxsize
    max_x = 0
    max_y = 0

    for hole in holes:
        min_y = min(min_y, hole[0])
        min_x = min(min_x, hole[1])
        max_y = max(max_y, hole[0])
        max_x = max(max_x, hole[1])

    grid = build_grid(holes, ((max_y - min_y) + 1, (max_x - min_x) + 1), (min_y, min_x))

    for y,_ in enumerate(grid):
        if not grid[y][0].hole and grid[y][0].outside == None:
            flood_fill(grid, (y, 0))

        if not grid[y][len(grid[0]) - 1].hole and grid[y][len(grid[0]) - 1].outside == None:
            flood_fill(grid, (y, len(grid[0]) - 1))

    for x,_ in enumerate(grid[0]):
        if not grid[0][x].hole and grid[0][x].outside == None:
            flood_fill(grid, (0, x))

        if not grid[len(grid) - 1][x].hole and grid[len(grid) - 1][x].outside == None:
            flood_fill(grid, (len(grid) - 1, 0))

    result = 0
    for row in grid:
        for tile in row:
            if tile.outside == None:
                result += 1

    return str(result)


def part2(data, test=False) -> str:
    area, y, x = 0, 1, 1

    for line in data:
        color = line.split(" ")[ -1 ]

        length = int(color[2:-2], 16)

        ny, nx = y, x

        if int(color[-2]) == 0:
            nx += length

        elif int(color[-2]) == 1:
            ny += length

        elif int(color[-2]) == 2:
            nx -= length

        elif int(color[-2]) == 3:
            ny -= length

        area += x * ny - nx * y + abs( nx - x ) + abs( ny - y )
        x, y = nx, ny

    result = area // 2 + 1

    return str(result)
