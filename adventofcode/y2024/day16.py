
from aoc import Directions as D
import heapq
from sys import maxsize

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

def get_distances(grid, start):
    dist_heap = [(0, (start, ">"))]
    visited = {}

    while len(dist_heap) > 0:
        dist, current_dir = heapq.heappop(dist_heap)
        current, dir = current_dir
        dir = D.get_direction(dir)

        if current_dir in visited:
            continue

        visited[current_dir] = dist

        n_f = D.next_step(dir, current)
        if grid[n_f[0]][n_f[1]]:
            heapq.heappush(dist_heap, (1 + dist, (n_f, D.get_character(dir))))

        n_l = D.next_step((D.turn_left(dir)), current)
        if grid[n_l[0]][n_l[1]]:
            heapq.heappush(dist_heap, (1000 + dist, (current, D.get_character(D.turn_left(dir)))))

        n_r = D.next_step((D.turn_right(dir)), current)
        if grid[n_r[0]][n_r[1]]:
            heapq.heappush(dist_heap, (1000 + dist, (current, D.get_character(D.turn_right(dir)))))

    return visited


def count_tiles(end, visited):
    target_score = maxsize
    target_state = ''
    for v in visited:
        if v[0] == end:
            target_score = min(target_score, visited[v])
    for v in visited:
        if v[0] == end and visited[v] == target_score:
            target_state = v
    dist_heap = [target_state]
    seen = set()

    while len(dist_heap) > 0:
        current, dir_char = dist_heap.pop(0)

        seen.add(current)
        dir = D.get_direction(dir_char)

        next_dir = D.turn_around(dir)
        n_f = D.next_step(next_dir, current)
        if (n_f, dir_char) in visited and visited[(n_f, dir_char)] + 1 == visited[(current, dir_char)]:
            dist_heap.append((n_f, dir_char))

        d_l = D.get_character(D.turn_left(dir))
        if (current, d_l) in visited and visited[(current, d_l)] + 1000 == visited[(current, dir_char)]:
            dist_heap.append((current, d_l))

        d_r = D.get_character(D.turn_right(dir))
        if (current, d_r) in visited and visited[(current, d_r)] + 1000 == visited[(current, dir_char)]:
            dist_heap.append((current, d_r))

    return len(seen)


def part1(data, test=False) -> str:
    maze, start, end = parse_input(data)
    visited = get_distances(maze, start)
    result = maxsize
    for v in visited:
        if v[0] == end:
            result = min(result, visited[v])
    return str(result)

def part2(data, test=False) -> str:
    maze, start, end = parse_input(data)
    visited = get_distances(maze, start)
    result = count_tiles(end, visited)
    return str(result)

