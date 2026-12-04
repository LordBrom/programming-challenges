
def walk_path(directions):
    paths = {
        "r": 0,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5,
    }
    pos = 0
    steps = 0
    for step in directions:
        if paths[step] == pos:
            steps += 6
        elif paths[step] > pos:
            steps += paths[step] - pos
            pos = paths[step]
        else:
            steps += 6 - (pos - paths[step])
            pos = paths[step]

    return steps

def part1(data, test=False) -> str:
    result = walk_path(data[0])
    return str(result)


def part2(data, test=False) -> str:
    path_order = "rvbgyo"
    dir = ""
    for path in path_order:
        dir += path * data[0].count(path)
    result = walk_path(dir)
    return str(result)
