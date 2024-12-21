from aoc import get_neighbors, manhattan_distance

def parse_input(data):
    maze = []
    start = []
    end = []

    for r in range(len(data)):
        n_r = []
        for c in range(len(data[r])):
            if data[r][c] == "S":
                n_r.append(True)
                start = (r, c)
            elif data[r][c] == "E":
                n_r.append(True)
                end = (r, c)
            elif data[r][c] == ".":
                n_r.append(True)
            else:
                n_r.append(False)
        maze.append(n_r)

    return maze, start, end

def find_path(grid, pos, end):
    path = []
    while pos != end:
        path.append(pos)
        pos = [n for n in get_neighbors(grid, pos[0], pos[1]) if not n in path and grid[n[0]][n[1]]][0]
    path.append(end)
    return path

def part1(data, test=False) -> str:
    result = 0
    maze, start, end = parse_input(data)
    threshold = 100
    if test:
        threshold = 20

    cheat = 2
    path = find_path(maze, start, end)
    base = len(path) - 1
    target = base - threshold

    for s,sp in enumerate(path):
        for e,ep in enumerate(reversed(path)):
            if s >= (len(path) - e):
                continue
            cheat_dist = manhattan_distance(sp, ep)
            if cheat_dist <= cheat:
                if target >= (s + cheat_dist + e):
                    result += 1

    return str(result)


def part2(data, test=False) -> str:
    result = 0
    maze, start, end = parse_input(data)
    threshold = 100
    if test:
        threshold = 50

    cheat = 20
    path = find_path(maze, start, end)
    base = len(path) - 1
    target = base - threshold

    for s,sp in enumerate(path):
        for e,ep in enumerate(reversed(path)):
            if s >= (len(path) - e):
                continue
            cheat_dist = manhattan_distance(sp, ep)
            if cheat_dist <= cheat:
                if target >= (s + cheat_dist + e):
                    result += 1

    return str(result)
