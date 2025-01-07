import re
from colorama import Fore, Style
from aoc import Directions as D

def parse_input(data, s=(37, 27)):
    nodes = [[0 for _ in range(s[0])] for _ in range(s[1])]
    reStr = "/dev/grid/node-x([0-9]+)-y([0-9]+)[ ]+([0-9]+)T[ ]+([0-9]+)T[ ]+([0-9]+)T[ ]+([0-9]+)%"
    zero = []
    for line in data:
        reResult = re.search(reStr, line)
        if reResult == None:
            continue
        x = int(reResult.group(1))
        y = int(reResult.group(2))
        size = int(reResult.group(3))
        used = int(reResult.group(4))

        if used == 0:
            zero = [y, x]

        nodes[y][x] = [used, size]
    return nodes, zero

def print_nodes(nodes):
    for row in nodes:
        row_str = ""
        for n in row:
            if n[0] == 'G':
                row_str += Fore.GREEN
            elif n[0] > 100:
                row_str += Fore.RED
            elif n[0] == 0:
                row_str += Fore.YELLOW
            row_str += str(n[0]) + "/"
            row_str += str(n[1]) + Style.RESET_ALL
            spacing = 3 - ( (len(str(n[1])) + len(str(n[0]))) - 4)
            row_str += " " * spacing
        print(row_str)

def part1(data, test=False) -> str:
    if test:
        nodes, _ = parse_input(data, [3,3])
    else:
        nodes, _ = parse_input(data)

    result = 0
    for ay in range(len(nodes)):
        for ax in range(len(nodes[ay])):
            for by in range(len(nodes)):
                for bx in range(len(nodes[by])):
                    if ay == by and ax == bx:
                        continue
                    if nodes[ay][ax][0] != 0 and nodes[ay][ax][0] <= nodes[by][bx][1] - nodes[by][bx][0]:
                        result += 1

    return str(result)


def part2(data, test=False) -> str:
    if test:
        nodes, pos = parse_input(data, [3,3])
    else:
        nodes, pos = parse_input(data)
    steps = 0
    nodes[0][-1][0] = 'G'
    while True:
        print_nodes(nodes)

        if nodes[0][0][0] == 'G':
            break

        op = input()
        if not op in ['w', 'a', 's', 'd']:
            continue
        next_pos = D.next_step(D.get_direction(op), pos)
        if nodes[next_pos[0]][next_pos[1]][0] == "G":
            nodes[pos[0]][pos[1]][0] = 'G'
            nodes[next_pos[0]][next_pos[1]][0] = 0
            steps += 1

        elif nodes[next_pos[0]][next_pos[1]][0] <= nodes[pos[0]][pos[1]][1] - nodes[pos[0]][pos[1]][0]:

            nodes[pos[0]][pos[1]][0] += nodes[next_pos[0]][next_pos[1]][0]
            nodes[next_pos[0]][next_pos[1]][0] -= nodes[next_pos[0]][next_pos[1]][0]
            steps += 1

        pos = next_pos

    # 209 = 35 (moves to get 0 space to initial Goal space) + 34 * 5 (Takes a 5 step pattern to move G once)
    return str(steps)
