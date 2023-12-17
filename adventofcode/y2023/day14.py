from typing import List

class Rock:
    def __init__(self, y, x, round = False) -> None:
        self.x = x
        self.y = y
        self.round = round
        self.dir = 0

    def __str__(self) -> str:
        return f'{self.x}, {self.y} ({self.round})'

    def __lt__(self, __o: 'Rock') -> bool:
        if self.dir == 0:
            return self.y < __o.y
        if self.dir == 1:
            return self.x < __o.x
        if self.dir == 2:
            return self.y > __o.y
        if self.dir == 3:
            return self.x > __o.x
        return self.y < __o.y

    def fall(self, grid, dir = 0):

        newY,newX = self.y, self.x

        check_range = 0
        if dir == 0:
            check_range = reversed(range(self.y))

        elif dir == 1:
            check_range = reversed(range(self.x))

        elif dir == 2:
            check_range = range(self.y + 1, len(grid))

        elif dir == 3:
            check_range = range(self.x + 1, len(grid[0]))

        newY = self.y
        for i in check_range:
            if dir in [0,2]:
                if grid[i][self.x] != None:
                    break
                newY = i
            else:
                if grid[self.y][i] != None:
                    break
                newX = i
        self.x = newX
        self.y = newY

        return self.y, self.x

    def get_load(self, grid):
        return len(grid) - self.y

def parse_input(data):
    grid = []
    rocks = []
    for y,row in enumerate(data):
        grid_row = []
        for x,node in enumerate(row):
            if node == ".":
                grid_row.append(None)
            else:
                new_rock = Rock(y, x, node == "O")
                grid_row.append(new_rock)
                if node == "O":
                    rocks.append(new_rock)
        grid.append(grid_row)
    return grid, rocks

def print_grid(grid):
    for row in grid:
        row_str = ""
        for node in row:
            if isinstance(node, Rock):
                if node.round:
                    row_str += "O"
                else:
                    row_str += "#"
            else:
                row_str += "."
        print(row_str)

def guess_seq_len(seq):
    guess = 1
    max_len = len(seq) / 2
    for x in range(2, int(max_len)):
        if seq[0:x] == seq[x:2*x] :
            return x

    return guess

def calc_load(grid):
    result = 0
    for y,row in enumerate(grid):
        for x,node in enumerate(row):
            if isinstance(node, Rock) and node.round:
                node.y = y
                node.x = x
                result += node.get_load(grid)

    return result

def part1(data, test=False) -> str:
    grid, rocks = parse_input(data)

    for rock in rocks:
        oldY,oldX = rock.y,rock.x
        newY, newX = rock.fall(grid)
        grid[oldY][oldX] = None
        grid[newY][newX] = rock

    return str(calc_load(grid))


def part2(data, test=False) -> str:
    grid, rocks = parse_input(data)
    cycles = 1000000000
    cycle = []
    for c in range(500):
        for dir in range(4):
            rocks.sort()

            for rock in rocks:
                oldY,oldX = rock.y,rock.x
                newY, newX = rock.fall(grid, dir)
                grid[oldY][oldX] = None
                grid[newY][newX] = rock
                rock.dir = (dir + 1) % 4

        load = calc_load(grid)

        cycle.append(load)

    for i in range(len(cycle)):
        seq_len = guess_seq_len(cycle[i:])
        if seq_len > 1:
            pattern = cycle[i:i + seq_len]
            position = ((cycles - i) % seq_len) - 1
            result = pattern[position]
            break

    return str(result)
