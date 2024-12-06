
from aoc import is_in_grid, Directions as D
import copy

def find_guard(data):
    new_data = []
    for line in data:
        new_data.append(list(line))

    for r in range(len(data)):
        for c in range(len(data[r])):
            if new_data[r][c] == "^":
                new_data[r][c] = "."
                return [r, c], new_data

def move_guard(grid, guard_pos):
    path = set()
    path_dir = set()
    guard_dir = D.NORTH
    while is_in_grid(grid, guard_pos[0], guard_pos[1]):
        if (guard_pos[0], guard_pos[1], guard_dir) in path_dir:
            return path_dir, True

        path.add((guard_pos[0], guard_pos[1]))
        path_dir.add((guard_pos[0], guard_pos[1], guard_dir))
        next_pos = guard_pos.copy()
        if guard_dir == D.NORTH:
            next_pos[0] -= 1
        elif guard_dir == D.SOUTH:
            next_pos[0] += 1
        elif guard_dir == D.EAST:
            next_pos[1] += 1
        elif guard_dir == D.WEST:
            next_pos[1] -= 1

        if is_in_grid(grid, next_pos[0], next_pos[1]) and grid[next_pos[0]][next_pos[1]] == "#":
            guard_dir = D.turn_right(guard_dir)
        else:
            guard_pos = next_pos

    return path, False

def part1(data, test=False) -> str:
    guard_pos, data = find_guard(data)
    path, _ = move_guard(data, guard_pos)

    return str(len(path))


def part2(data, test=False) -> str:
    result = 0

    guard_pos, data = find_guard(data)
    path, _ = move_guard(data, guard_pos)

    for pos in path:
        new_data = copy.deepcopy(data)
        new_data[pos[0]][pos[1]] = "#"
        _, check = move_guard(new_data, guard_pos)
        if check:
            result += 1

    return str(result)
