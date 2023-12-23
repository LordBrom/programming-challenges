import re
from aoc import get_neighbors
from typing import Dict

def follow_path(grid, position, end, path=[]):
    if position == end:
        return path

    best = []

    for nx, ny in get_neighbors(grid, position[1], position[0]):
        if grid[ny][nx] == "#":
            continue

        new_position = (ny, nx)
        new_path = path.copy()
        run_check = False
        while True:
            if new_position in new_path:
                break
            new_path.append(new_position)

            if grid[new_position[0]][new_position[1]] in ['^','>','v','<']:
                if grid[new_position[0]][new_position[1]] == "^":
                    new_position = (new_position[0] - 1, new_position[1])

                elif grid[new_position[0]][new_position[1]] == ">":
                    new_position = (new_position[0], new_position[1] + 1)

                elif grid[new_position[0]][new_position[1]] == "v":
                    new_position = (new_position[0] + 1, new_position[1])

                elif grid[new_position[0]][new_position[1]] == "<":
                    new_position = (new_position[0], new_position[1] - 1)

            else:
                next_neighbors = get_neighbors(grid, new_position[1], new_position[0])
                next_neighbors = [(n[1], n[0]) for n in next_neighbors if grid[n[1]][n[0]] != "#"]

                if len(next_neighbors) != 2:
                    # only run check for intersections and dead ends
                    run_check = True
                    break

                if not next_neighbors[0] in new_path:
                    new_position = next_neighbors[0]

                elif not next_neighbors[1] in new_path:
                    new_position = next_neighbors[1]

                else:
                    break

        if run_check:
            check = follow_path(grid, new_position, end, new_path)

            if check != None and len(check) > len(best):
                best = check

    return best

def follow_graph(graph, position, end, path=[], total=0):
    if position == end:
        return total

    best = 0

    for next in graph[position].connections:
        if next in path:
            continue
        new_path = path.copy()
        new_path.append(next)

        check = follow_graph(graph, next, end, new_path, total + graph[position].connections[next])

        if check != None and check > best:
            best = check

    return best

def parse_input(data, part2 = False):
    start, end = None, None
    grid = []
    for i,row in enumerate(data):
        if i == 0:
            start = (0, row.index("."))
        elif i == len(data) - 1:
            end = (i, row.index("."))

        if part2:
            grid.append([n for n in re.sub("([\^\>v\<])", ".", row)])
        else:
            grid.append([n for n in row])

    return grid, start, end

class Intersection():
    def __init__(self, y, x) -> None:
        self.y = y
        self.x = x
        self.connections: Dict[str, int] = {}

def build_graph(grid, start, end):
    intersections = {}
    done = set()
    queue = [start]
    while len(queue) > 0:
        current = queue.pop(0)
        if current in done:
            continue
        done.add(current)
        if not current in intersections:
            intersections[current] = Intersection(current[0], current[1])

        for nx, ny in get_neighbors(grid, current[1], current[0]):
            step = (ny, nx)
            if grid[step[0]][step[1]] == "#":
                continue
            dist = 1
            path = set()
            path.add(current)
            while True:
                path.add(step)
                neighbors = get_neighbors(grid, step[1], step[0])
                neighbors = [(n[1], n[0]) for n in neighbors if grid[n[1]][n[0]] != "#"]
                if len(neighbors) != 2:
                    break

                if not neighbors[0] in path:
                    step = neighbors[0]
                    dist += 1

                elif not neighbors[1] in path:
                    step = neighbors[1]
                    dist += 1

            if not step in intersections:
                intersections[step] = Intersection(step[0], step[1])

            intersections[current].connections[step] = dist
            intersections[step].connections[current] = dist
            queue.append(step)

    return intersections


def part1(data, test=False) -> str:
    grid, start, end = parse_input(data)
    return str(len(follow_path(grid, start, end, [])))


def part2(data, test=False) -> str:
    grid, start, end = parse_input(data, True)
    intersections = build_graph(grid, start, end)
    return str(follow_graph(intersections, start, end, []))
