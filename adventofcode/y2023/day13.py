
import numpy as np

def parse_inputs(data):
    grids = []
    grid = []
    while len(data):
        line = data.pop(0)
        if line == "":
            grids.append(grid)
            grid = []
        else:
            grid.append([n for n in line])
    grids.append(np.array(grid))

    return grids

def find_mirror(grid, og_position = -1, rotated = False):
    for i,_ in enumerate(grid):
        if (i, rotated) == og_position:
            continue

        mirror = True
        for j in range(i + 1):
            if i - j < 0 or i + (j + 1) >= len(grid):
                break
            if "".join(grid[i - j]) != "".join(grid[i + (j + 1)]):
                mirror = False
                break
        if mirror:
            break

    if i == len(grid) - 1:
        if rotated == False:
            return find_mirror(np.rot90(grid, axes=(1,0)), og_position, True)
        else:
            return 0, (0, 0)

    if rotated:
        return (i + 1), (i, rotated)

    return (i + 1) * 100, (i, rotated)

def move_line(grid):
    og_position = find_mirror(grid)[1]

    for i,row in enumerate(grid):
        for j,_ in enumerate(row):
            new_grid = np.array([r[:] for r in grid])
            if new_grid[i][j] == ".":
                new_grid[i][j] = "#"
            else:
                new_grid[i][j] = "."
            new_line = find_mirror(new_grid, og_position)[0]
            if new_line != 0:
                return new_line


def part1(data, test=False) -> str:
    grids = parse_inputs(data)
    result = 0
    for grid in grids:
        result += find_mirror(grid)[0]
    return str(result)


def part2(data, test=False) -> str:
    grids = parse_inputs(data)
    result = 0
    for grid in grids:
        result += move_line(grid)
    return str(result)
