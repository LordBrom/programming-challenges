
from aoc import is_in_grid

def find_antenna(data):
    antenna = {}
    for r in range(len(data)):
        for c in range(len(data[r])):
            if data[r][c] != ".":
                if not data[r][c] in antenna:
                    antenna[data[r][c]] = []
                antenna[data[r][c]].append([r,c])
    return antenna



def part1(data, test=False) -> str:
    antenna = find_antenna(data)
    path = set()
    for freq in antenna:
        for i in range(len(antenna[freq])):
            for j in range(i + 1, len(antenna[freq])):
                anti_r = antenna[freq][i][0] - antenna[freq][j][0]
                anti_c = antenna[freq][i][1] - antenna[freq][j][1]
                if is_in_grid(data, antenna[freq][i][0] + anti_r, antenna[freq][i][1] + anti_c):
                    path.add((antenna[freq][i][0] + anti_r, antenna[freq][i][1] + anti_c))
                if is_in_grid(data, antenna[freq][j][0] - anti_r, antenna[freq][j][1] - anti_c):
                    path.add((antenna[freq][j][0] - anti_r, antenna[freq][j][1] - anti_c))

    return str(len(path))


def part2(data, test=False) -> str:
    antenna = find_antenna(data)
    path = set()
    for freq in antenna:
        for i in range(len(antenna[freq])):
            path.add((antenna[freq][i][0], antenna[freq][i][1]))
            for j in range(i + 1, len(antenna[freq])):
                anti_r = antenna[freq][i][0] - antenna[freq][j][0]
                anti_c = antenna[freq][i][1] - antenna[freq][j][1]
                mul = 1
                while is_in_grid(data, antenna[freq][i][0] + (anti_r * mul), antenna[freq][i][1] + (anti_c * mul)):
                    path.add((antenna[freq][i][0] + (anti_r * mul), antenna[freq][i][1] + (anti_c * mul)))
                    mul += 1
                mul = 1
                while is_in_grid(data, antenna[freq][j][0] - (anti_r * mul), antenna[freq][j][1] - (anti_c * mul)):
                    path.add((antenna[freq][j][0] - (anti_r * mul), antenna[freq][j][1] - (anti_c * mul)))
                    mul += 1

    return str(len(path))
