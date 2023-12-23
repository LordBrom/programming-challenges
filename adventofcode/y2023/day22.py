import re
from copy import deepcopy

class Brick():
    def __init__(self, start, end, name) -> None:
        self.start = start
        self.end = end
        self.name = name

    def __str__(self) -> str:
        return self.name + ": " + str(self.start) + '~' + str(self.end)

    def __lt__(self, __o: object) -> bool:
        return isinstance(__o, Brick) and self.start[2] < __o.start[2]

    def fall(self, bricks):
        fell = False
        while self.start[2] != 1 and len(self.bricks_below(bricks)) == 0:
            self.start[2] -= 1
            self.end[2] -= 1
            fell = True
        return fell

    def bricks_below(self, bricks):
        below = []
        for brick in bricks:
            if brick.end[2] != self.start[2] - 1:
                continue

            if self.check_overlap(brick):
                below.append(brick)

        return below

    def bricks_above(self, bricks):
        above = []
        for brick in bricks:
            if brick.start[2] != self.end[2] + 1:
                continue

            if self.check_overlap(brick):
                above.append(brick)

        return above

    def check_overlap(self, brick: 'Brick'):
        if ( min(brick.end[0], brick.start[0]) > max(self.end[0], self.start[0]) or \
             max(brick.end[0], brick.start[0]) < min(self.end[0], self.start[0])) or \
            (min(brick.end[1], brick.start[1]) > max(self.end[1], self.start[1]) or \
             max(brick.end[1], brick.start[1]) < min(self.end[1], self.start[1])):
            return False
        return True

def parse_bricks(data):
    bricks = []
    re_str = "([0-9]+),([0-9]+),([0-9]+)~([0-9]+),([0-9]+),([0-9]+)"
    for i,line in enumerate(data):
        re_result = re.search(re_str, line)
        start = [int(re_result.group(1)), int(re_result.group(2)), int(re_result.group(3))]
        end = [int(re_result.group(4)), int(re_result.group(5)), int(re_result.group(6))]
        if end[2] < start[2]:
            start, end = end, start

        bricks.append(Brick(start, end, chr(i + 97)))

    return bricks

def part1(data, test=False) -> str:
    bricks = parse_bricks(data)
    bricks.sort()
    for brick in bricks:
        brick.fall(bricks)

    result = 0
    for brick in bricks:
        safe = True
        for above in brick.bricks_above(bricks):
            if len(above.bricks_below(bricks)) == 1:
                safe = False
                break
        if safe:
            result += 1

    return str(result)


def part2(data, test=False) -> str:
    bricks = parse_bricks(data)
    bricks.sort()
    for brick in bricks:
        brick.fall(bricks)

    result = 0

    for i, brick in enumerate(bricks):
        for above in brick.bricks_above(bricks):
            if len(above.bricks_below(bricks)) == 1:
                bricks_copy = deepcopy(bricks)
                bricks_copy.pop(i)
                for bc in bricks_copy:
                    if bc.fall(bricks_copy):
                        result += 1
                break

    return str(result)

