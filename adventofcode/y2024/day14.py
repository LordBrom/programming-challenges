from aoc import print_grid, get_neighbors
import re


def map_region(grid, start, points):
    to_check = set()
    to_check.add(start)
    visited = set()

    while len(to_check):
        current = to_check.pop()
        visited.add(current)
        for n in get_neighbors(grid, current[0], current[1]):
            if n in points and not n in visited:
                to_check.add(n)

    return visited

RE_STR = "p=([0-9]+),([0-9]+) v=([-0-9]+),([-0-9]+)"

def parse_input(data):
    bots = []
    for line in data:
        re_result = re.search(RE_STR, line)
        new_bot = {}
        new_bot['p_x'] = int(re_result.group(1))
        new_bot['p_y'] = int(re_result.group(2))
        new_bot['x'] = int(re_result.group(3))
        new_bot['y'] = int(re_result.group(4))
        bots.append(new_bot)

    return bots


def part1(data, test=False) -> str:

    space_h =103
    space_w = 101
    steps = 100

    r = [0, 0, 0, 0]

    bots = parse_input(data)

    for bot in bots:

        e_x  = (bot['p_x'] + bot['x'] * steps) % space_w
        e_y  = (bot['p_y'] + bot['y'] * steps) % space_h

        if e_x < (space_w // 2):
            if e_y < (space_h // 2):
                r[0] += 1
            elif e_y > (space_h // 2):
                r[1] += 1
        elif e_x > (space_w // 2):
            if e_y < (space_h // 2):
                r[2] += 1
            elif e_y > (space_h // 2):
                r[3] += 1

    return str(r[0] * r[1] * r[2] * r[3])


def part2(data, test=False) -> str:
    bots = parse_input(data)

    space_h =103
    space_w = 101

    count = 6675

    b = []
    for _ in range(space_h):
        n_b = []
        for _ in range(space_w):
            n_b.append(".")
        b.append(n_b)

    while True:
        count -= 1
        pos = []
        for bot in bots:
            e_x  = (bot['p_x'] + bot['x'] * count) % space_w
            e_y  = (bot['p_y'] + bot['y'] * count) % space_h

            pos.append((e_y, e_x))

        check = 0
        center = ()
        checked:set[()] = set()
        for p in pos:
            if not p in checked:
                region =  map_region(b, p, pos)
                checked = checked.union(region)
                if len(region) > check:
                    center = p
                    check = len(region)
        if check > 20:
            return str(count)

    return str("")
