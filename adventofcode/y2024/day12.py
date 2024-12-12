
from aoc import get_neighbors, is_in_grid, Directions as D


def map_region(grid, start):
    region_marker = grid[start[0]][start[1]]
    region = []

    to_check = set()
    to_check.add(start)

    while len(to_check):
        current = to_check.pop()
        region.append(current)
        for n in get_neighbors(grid, current[0], current[1]):
            if grid[n[0]][n[1]] == region_marker:
                if not n in region:
                    to_check.add(n)

    return region

def parse_regions(data):
    regions = {}
    for r in range(len(data)):
        for c in range(len(data[r])):
            if not data[r][c] in regions:
                regions[data[r][c]] = []
            marked = False
            for region in regions[data[r][c]]:
                if (r,c) in region:
                    marked = True
            if not marked:
                regions[data[r][c]].append(map_region(data, (r,c)))
    return regions

def count_sides(grid, plot, checked = set()):
    sides = 0
    marker = grid[plot[0][0]][plot[0][1]]
    for p in plot:
        if not p in checked:
            start = list(p)
            break
    current = start.copy()
    if not is_in_grid(grid, current[0] + 1, current[1]) or grid[current[0] + 1][current[1]] != marker:
        dir = D.EAST
    elif not is_in_grid(grid, current[0] - 1, current[1]) or grid[current[0] - 1][current[1]] != marker:
        dir = D.WEST
    elif not is_in_grid(grid, current[0], current[1] + 1) or grid[current[0]][current[1] + 1] != marker:
        dir = D.NORTH
    elif not is_in_grid(grid, current[0], current[1] - 1) or grid[current[0]][current[1] - 1] != marker:
        dir = D.SOUTH
    else:
        checked.add((start[0], start[1]))
        return 0, checked

    start_dir = dir
    while not(current == start and dir == start_dir) or sides < 4:
        checked.add((current[0], current[1]))

        if dir == D.SOUTH:
            if is_in_grid(grid, current[0] + 1, current[1]) and grid[current[0] + 1][current[1]] == marker:
                if is_in_grid(grid, current[0] + 1, current[1] - 1) and grid[current[0] + 1][current[1] - 1] == marker:
                    sides += 1
                    dir = D.turn_right(dir)
                    current[0] += 1
                    current[1] -= 1
                else:
                    current[0] += 1
            else:
                sides += 1
                dir = D.turn_left(dir)

        elif dir == D.EAST:
            if is_in_grid(grid, current[0], current[1] + 1) and grid[current[0]][current[1] + 1] == marker:
                if is_in_grid(grid, current[0] + 1, current[1] + 1) and grid[current[0] + 1][current[1] + 1] == marker:
                    sides += 1
                    dir = D.turn_right(dir)
                    current[0] += 1
                    current[1] += 1
                else:
                    current[1] += 1
            else:
                sides += 1
                dir = D.turn_left(dir)

        elif dir == D.NORTH:
            if is_in_grid(grid, current[0] - 1, current[1]) and grid[current[0] - 1][current[1]] == marker:
                if is_in_grid(grid, current[0] - 1, current[1] + 1) and grid[current[0] - 1][current[1] + 1] == marker:
                    sides += 1
                    dir = D.turn_right(dir)
                    current[0] -= 1
                    current[1] += 1
                else:
                    current[0] -= 1
            else:
                sides += 1
                dir = D.turn_left(dir)

        elif dir == D.WEST:
            if is_in_grid(grid, current[0], current[1] - 1) and grid[current[0]][current[1] - 1] == marker:
                if is_in_grid(grid, current[0] - 1, current[1] - 1) and grid[current[0] - 1][current[1] - 1] == marker:
                    sides += 1
                    dir = D.turn_right(dir)
                    current[0] -= 1
                    current[1] -= 1
                else:
                    current[1] -= 1
            else:
                sides += 1
                dir = D.turn_left(dir)

    for p in plot:
        if not p in checked:
            new_sides, checked = count_sides(grid, plot, checked)
            sides += new_sides

    return sides, checked


def part1(data, test=False) -> str:
    result = 0
    regions = parse_regions(data)

    for region_marker in regions:
        for plot in regions[region_marker]:
            perimeter = 0
            for tile in plot:
                ns = get_neighbors(data, tile[0], tile[1])
                perimeter += 4 - len(ns)
                for n in ns:
                    if data[n[0]][n[1]] != region_marker:
                        perimeter += 1

            result += perimeter * len(plot)

    return str(result)


def part2(data, test=False) -> str:
    result = 0
    regions = parse_regions(data)

    for region_marker in regions:
        for plot in regions[region_marker]:
            sides,_ = count_sides(data, plot)
            result += sides * len(plot)

    return str(result)
