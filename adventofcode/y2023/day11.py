
from aoc import manhattan_distance, Point

def parse_input(data, part2 = False):
    galaxies = []
    y_offset = 0
    x_check = {}

    offset_multiplier = 1
    if part2:
        offset_multiplier = 1000000

    for x,col in enumerate(data):
        for y,node in enumerate(col):
            if not y in x_check:
                x_check[y] = 0
            if node == "#":
                x_check[y] += 1

    x_offset = 0
    for y,row in enumerate(data):
        galaxy_found = False
        for x,node in enumerate(row):
            x_offset = len([n for n in x_check if n < x and x_check[n] == 0])

            if node == "#":
                galaxy_found = True
                y_position = y + ((y_offset * offset_multiplier) - y_offset)
                x_position = x + ((x_offset * offset_multiplier) - x_offset)
                galaxies.append( Point(y_position, x_position) )

        if not galaxy_found:
            y_offset += 1

    return galaxies


def get_distances(galaxies):

    result = 0
    for i,g1 in enumerate(galaxies):
        for j,g2 in enumerate(galaxies):
            if j <= i:
                continue
            result += manhattan_distance(g1.as_tuple(), g2.as_tuple())
    return result


def part1(data, test=False) -> str:
    galaxies = parse_input(data)

    return str(get_distances(galaxies))


def part2(data, test=False) -> str:
    galaxies = parse_input(data, True)

    return str(get_distances(galaxies))
