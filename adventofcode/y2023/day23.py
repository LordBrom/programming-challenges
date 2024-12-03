from aoc import get_neighbors

def follow_path(grid, position, end, path=[]):
    if position == end:
        return path

    best = path
    for nx, ny in get_neighbors(grid, position[1], position[0]):
        if grid[ny][nx] == "#":
            continue

        next_position = (ny, nx)
        path_copy = path.copy()
        check_position = False
        while True:
            if next_position in path_copy:
                break
            path_copy.append(next_position)

            if grid[next_position[0]][next_position[1]] in ['^','>','v','<']:
                if grid[next_position[0]][next_position[1]] == "^":
                    next_position = (next_position[0] - 1, next_position[1])

                elif grid[next_position[0]][next_position[1]] == ">":
                    next_position = (next_position[0], next_position[1] + 1)

                elif grid[next_position[0]][next_position[1]] == "v":
                    next_position = (next_position[0] + 1, next_position[1])

                elif grid[next_position[0]][next_position[1]] == "<":
                    next_position = (next_position[0], next_position[1] - 1)

            else:
                next_neighbors = get_neighbors(grid, next_position[1], next_position[0])
                next_neighbors = [(n[1], n[0]) for n in next_neighbors if grid[n[1]][n[0]] != "#"]

                if len(next_neighbors) != 2:
                    # only run check for intersections and dead ends
                    check_position = True
                    break

                if not next_neighbors[0] in path_copy:
                    next_position = next_neighbors[0]

                elif not next_neighbors[1] in path_copy:
                    next_position = next_neighbors[1]

                else:
                    break

        if check_position:
            check = follow_path(grid, next_position, end, path_copy)

            if len(check) > len(best):
                best = check

    return best

def follow_graph(graph, position, end, path=[], total=0):
    if position == end:
        return total

    best = 0
    for next in graph[position]:
        if next in path:
            continue
        new_path = path.copy()
        new_path.append(next)

        best = max(best, follow_graph(graph, next, end, new_path, total + graph[position][next]))

    return best

def build_graph(data, start):
    nodes = {}
    done = set()
    queue = [start]
    while len(queue) > 0:
        current = queue.pop(0)
        if current in done:
            continue
        done.add(current)
        if not current in nodes:
            nodes[current] = {}

        for nx, ny in get_neighbors(data, current[1], current[0]):
            step = (ny, nx)
            if data[step[0]][step[1]] == "#":
                continue
            dist = 1
            path = set()
            path.add(current)
            while True:
                path.add(step)
                neighbors = get_neighbors(data, step[1], step[0])
                neighbors = [(n[1], n[0]) for n in neighbors if data[n[1]][n[0]] != "#"]
                if len(neighbors) != 2:
                    break

                if not neighbors[0] in path:
                    step = neighbors[0]
                    dist += 1

                elif not neighbors[1] in path:
                    step = neighbors[1]
                    dist += 1

            if not step in nodes:
                nodes[step] = {}

            nodes[current][step] = dist
            nodes[step][current] = dist
            queue.append(step)

    return nodes

def part1(data, test=False) -> str:
    start, end = (0, data[0].index(".")), (len(data) - 1, data[len(data) - 1].index("."))
    return str(len(follow_path(data, start, end, [])))


def part2(data, test=False) -> str:
    start, end = (0, data[0].index(".")), (len(data) - 1, data[len(data) - 1].index("."))
    graph = build_graph(data, start)
    return str(follow_graph(graph, start, end, []))
