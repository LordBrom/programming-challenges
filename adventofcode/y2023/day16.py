from aoc import Directions as D

def follow_light(tile_grid, start_pos = (0, 0), start_dir = D.EAST):
    dist_heap = [(start_pos, start_dir)]
    visited = set()
    energized = set()

    while len(dist_heap):
        current, dir = dist_heap.pop(0)
        y, x = current

        if y < 0 or y >= len(tile_grid):
            continue
        if x < 0 or x >= len(tile_grid[0]):
            continue
        if (current, dir) in visited:
            continue

        visited.add((current, dir))
        energized.add(current)

        if tile_grid[y][x] == ".":
            if dir == D.NORTH:
                dist_heap.append(((y - 1, x), D.NORTH))
            elif dir == D.EAST:
                dist_heap.append(((y, x + 1), D.EAST))
            elif dir == D.SOUTH:
                dist_heap.append(((y + 1, x), D.SOUTH))
            elif dir == D.WEST:
                dist_heap.append(((y, x - 1), D.WEST))

        elif tile_grid[y][x] == "-":
            if dir in [D.NORTH, D.SOUTH]:
                dist_heap.append(((y, x + 1), D.EAST))
                dist_heap.append(((y, x - 1), D.WEST))
            elif dir == D.EAST:
                dist_heap.append(((y, x + 1), D.EAST))
            elif dir == D.WEST:
                dist_heap.append(((y, x - 1), D.WEST))

        elif tile_grid[y][x] == "|":
            if dir in [D.EAST, D.WEST]:
                dist_heap.append(((y - 1, x), D.NORTH))
                dist_heap.append(((y + 1, x), D.SOUTH))
            elif dir == D.NORTH:
                dist_heap.append(((y - 1, x), D.NORTH))
            elif dir == D.SOUTH:
                dist_heap.append(((y + 1, x), D.SOUTH))

        elif tile_grid[y][x] == "\\":
            if dir == D.NORTH:
                dist_heap.append(((y, x - 1), D.WEST))
            elif dir == D.EAST:
                dist_heap.append(((y + 1, x), D.SOUTH))
            elif dir == D.SOUTH:
                dist_heap.append(((y, x + 1), D.EAST))
            elif dir == D.WEST:
                dist_heap.append(((y - 1, x), D.NORTH))

        elif tile_grid[y][x] == "/":
            if dir == D.NORTH:
                dist_heap.append(((y, x + 1), D.EAST))
            elif dir == D.EAST:
                dist_heap.append(((y - 1, x), D.NORTH))
            elif dir == D.SOUTH:
                dist_heap.append(((y, x - 1), D.WEST))
            elif dir == D.WEST:
                dist_heap.append(((y + 1, x), D.SOUTH))

    return energized


def parse_input(data):
    tile_grid = []
    for row in data:
        tile_grid.append([l for l in row])
    return tile_grid

def print_grid(tile_grid, energized):
    print(energized)
    for y,row in enumerate(tile_grid):
        row_str = ""
        for x,_ in enumerate(row):
            if (y,x) in energized:
                row_str += "#"
            else:
                row_str += "."
        print(row_str)
    input()

def part1(data, test=False) -> str:
    tile_grid = parse_input(data)
    energized = follow_light(tile_grid)

    return str(len(energized))


def part2(data, test=False) -> str:
    tile_grid = parse_input(data)
    result = 0

    for i,_ in enumerate(tile_grid):
        result = max(result, len(follow_light(tile_grid, (0, i), D.SOUTH)))
        result = max(result, len(follow_light(tile_grid, (len(tile_grid) - 1, i), D.NORTH)))

    for i,_ in enumerate(tile_grid[0]):
        result = max(result, len(follow_light(tile_grid, (i, len(tile_grid[0]) - 1), D.EAST)))
        result = max(result, len(follow_light(tile_grid, (i, 0), D.WEST)))

    return str(result)
