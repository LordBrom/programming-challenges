import heapq
from aoc import get_neighbors, Directions as D

#NS_SHAPE = "|"
#EW_SHAPE = "-"
#NE_SHAPE = "L"
#ES_SHAPE = "F"
#SW_SHAPE = "7"
#WN_SHAPE = "J"

#sed -i -e 's/F/┌/g' -e 's/7/┐/g' -e 's/|/│/g' -e 's/J/┘/g' -e 's/-/─/g' -e 's/L/└/g' day10.in

NS_SHAPE = "│"
EW_SHAPE = "─"
ES_SHAPE = "┌"
NE_SHAPE = "└"
SW_SHAPE = "┐"
WN_SHAPE = "┘"

START  = "S"

class Pipe():
    def __init__(self, x, y, shape) -> None:
        self.x = x
        self.y = y
        self.shape = shape
        self.north = None
        self.east = None
        self.south = None
        self.west = None
        self.starting = shape == START
        self.distance = -1
        self.main_loop = shape == START

    def __eq__(self, __o: object) -> bool:
        return (
            isinstance(__o, Pipe)
            and self.x == __o.x
            and self.y == __o.y
        )

    def __str__(self) -> str:
        return f'{self.x}, {self.y}: {self.shape}'

    def set_start_shape(self, pipe_grid):
        if self.shape != START:
            return

        connections = [False, False, False, False]

        if self.y > 0 and isinstance(pipe_grid[self.y - 1][self.x], Pipe) and pipe_grid[self.y - 1][self.x].shape in [NS_SHAPE, SW_SHAPE, ES_SHAPE]:
            connections[0] = True
        if self.y < len(pipe_grid) - 1 and isinstance(pipe_grid[self.y + 1][self.x], Pipe) and pipe_grid[self.y + 1][self.x].shape in [NS_SHAPE, NE_SHAPE, WN_SHAPE]:
            connections[2] = True

        if self.x < len(pipe_grid[0]) - 1 and isinstance(pipe_grid[self.y][self.x + 1], Pipe) and pipe_grid[self.y][self.x + 1].shape in [EW_SHAPE, SW_SHAPE, WN_SHAPE]:
            connections[1] = True

        if self.x > 0 and isinstance(pipe_grid[self.y][self.x - 1], Pipe) and pipe_grid[self.y][self.x - 1].shape in [EW_SHAPE, NE_SHAPE, ES_SHAPE]:
            connections[3] = True

        if connections[0] and connections[1]:
            self.shape = NE_SHAPE
        elif connections[0] and connections[2]:
            self.shape = NS_SHAPE
        elif connections[0] and connections[3]:
            self.shape = WN_SHAPE
        elif connections[1] and connections[2]:
            self.shape = ES_SHAPE
        elif connections[1] and connections[3]:
            self.shape = EW_SHAPE
        elif connections[2] and connections[3]:
            self.shape = SW_SHAPE

    def set_neighbors(self, pipe_grid):
        if self.shape == NS_SHAPE:
            if self.y > 0:
                self.north = pipe_grid[self.y - 1][self.x]
            if self.y < len(pipe_grid) - 1:
                self.south = pipe_grid[self.y + 1][self.x]

        elif self.shape == EW_SHAPE:
            if self.x > 0:
                self.west = pipe_grid[self.y][self.x - 1]
            if self.x < len(pipe_grid[0]) - 1:
                self.east = pipe_grid[self.y][self.x + 1]

        elif self.shape == NE_SHAPE:
            if self.y > 0:
                self.north = pipe_grid[self.y - 1][self.x]
            if self.x < len(pipe_grid[0]) - 1:
                self.east = pipe_grid[self.y][self.x + 1]

        elif self.shape == WN_SHAPE:
            if self.y > 0:
                self.north = pipe_grid[self.y - 1][self.x]
            if self.x > 0:
                self.west = pipe_grid[self.y][self.x - 1]

        elif self.shape == SW_SHAPE:
            if self.y < len(pipe_grid) - 1:
                self.south = pipe_grid[self.y + 1][self.x]
            if self.x > 0:
                self.west = pipe_grid[self.y][self.x - 1]

        elif self.shape == ES_SHAPE:
            if self.y < len(pipe_grid) - 1:
                self.south = pipe_grid[self.y + 1][self.x]
            if self.x < len(pipe_grid[0]) - 1:
                self.east = pipe_grid[self.y][self.x + 1]

    def trace_pipe(self):
        result = 0
        first_run = None
        for i in range(2):
            dist = 0
            if first_run != D.NORTH and self.north != None:
                current_pipe = self.north
                direction = D.NORTH
                first_run = D.NORTH

            elif first_run != D.SOUTH and self.south != None:
                current_pipe = self.south
                direction = D.SOUTH
                first_run = D.SOUTH

            elif first_run != D.EAST and self.east != None:
                current_pipe = self.east
                direction = D.EAST
                first_run = D.EAST

            elif first_run != D.WEST and self.west != None:
                current_pipe = self.west
                direction = D.WEST
                first_run = D.WEST

            while current_pipe != self:
                dist += 1
                if current_pipe.distance == -1:
                    current_pipe.distance = dist
                else:
                    current_pipe.distance = min(dist, current_pipe.distance)

                if i != 0:
                    result = max(result, current_pipe.distance)
                else:
                    current_pipe.main_loop = True

                if direction != D.SOUTH and current_pipe.north != None:
                    current_pipe = current_pipe.north
                    direction = D.NORTH

                elif direction != D.WEST and current_pipe.east != None:
                    current_pipe = current_pipe.east
                    direction = D.EAST

                elif direction != D.NORTH and current_pipe.south != None:
                    current_pipe = current_pipe.south
                    direction = D.SOUTH

                elif direction != D.EAST and current_pipe.west != None:
                    current_pipe = current_pipe.west
                    direction = D.WEST

        return result

    def map_loop(self, pipe_grid):
        current_pipe = None
        if self.north != None:
            current_pipe = self.north
            direction = D.NORTH

        elif self.south != None:
            current_pipe = self.south
            direction = D.SOUTH

        elif self.east != None:
            current_pipe = self.east
            direction = D.EAST

        elif self.west != None:
            current_pipe = self.west
            direction = D.WEST

        while current_pipe != self:
            cpx = current_pipe.x
            cpy = current_pipe.y

            if direction != D.SOUTH and current_pipe.north != None:
                direction = D.NORTH

            elif direction != D.WEST and current_pipe.east != None:
                direction = D.EAST

            elif direction != D.NORTH and current_pipe.south != None:
                direction = D.SOUTH

            elif direction != D.EAST and current_pipe.west != None:
                direction = D.WEST

            if current_pipe.shape == NS_SHAPE:
                if 0 < cpx and isinstance(pipe_grid[cpy][cpx - 1], Ground):
                    pipe_grid[cpy][cpx - 1].in_loop = direction == D.NORTH

                if cpx < len(pipe_grid[0]) - 1 and isinstance(pipe_grid[cpy][cpx + 1], Ground):
                    pipe_grid[cpy][cpx + 1].in_loop = direction == D.SOUTH

            elif current_pipe.shape == EW_SHAPE:
                if 0 < cpy and isinstance(pipe_grid[cpy - 1][cpx], Ground):
                    pipe_grid[cpy - 1][cpx].in_loop = direction == D.EAST

                if cpy < len(pipe_grid) - 1 and isinstance(pipe_grid[cpy + 1][cpx], Ground):
                    pipe_grid[cpy + 1][cpx].in_loop = direction == D.WEST

            elif current_pipe.shape == ES_SHAPE:
                if 0 < cpx and isinstance(pipe_grid[cpy][cpx - 1], Ground):
                    pipe_grid[cpy][cpx - 1].in_loop = direction == D.EAST

                if cpx < len(pipe_grid[0]) - 1 and isinstance(pipe_grid[cpy][cpx + 1], Ground):
                    pipe_grid[cpy][cpx + 1].in_loop = direction == D.SOUTH

                if 0 < cpy and isinstance(pipe_grid[cpy - 1][cpx], Ground):
                    pipe_grid[cpy - 1][cpx].in_loop = direction == D.EAST

                if cpy < len(pipe_grid) - 1 and isinstance(pipe_grid[cpy + 1][cpx], Ground):
                    pipe_grid[cpy + 1][cpx].in_loop = direction == D.SOUTH

            elif current_pipe.shape == SW_SHAPE:
                if 0 < cpx and isinstance(pipe_grid[cpy][cpx - 1], Ground):
                    pipe_grid[cpy][cpx - 1].in_loop = direction == D.WEST

                if cpx < len(pipe_grid[0]) - 1 and isinstance(pipe_grid[cpy][cpx + 1], Ground):
                    pipe_grid[cpy][cpx + 1].in_loop = direction == D.SOUTH

                if 0 < cpy and isinstance(pipe_grid[cpy - 1][cpx], Ground):
                    pipe_grid[cpy - 1][cpx].in_loop = direction == D.SOUTH

                if cpy < len(pipe_grid) - 1 and isinstance(pipe_grid[cpy + 1][cpx], Ground):
                    pipe_grid[cpy + 1][cpx].in_loop = direction == D.WEST

            elif current_pipe.shape == WN_SHAPE:
                if 0 < cpx and isinstance(pipe_grid[cpy][cpx - 1], Ground):
                    pipe_grid[cpy][cpx - 1].in_loop = direction == D.NORTH

                if cpx < len(pipe_grid[0]) - 1 and isinstance(pipe_grid[cpy][cpx + 1], Ground):
                    pipe_grid[cpy][cpx + 1].in_loop = direction == D.WEST

                if 0 < cpy and isinstance(pipe_grid[cpy - 1][cpx], Ground):
                    pipe_grid[cpy - 1][cpx].in_loop = direction == D.NORTH

                if cpy < len(pipe_grid) - 1 and isinstance(pipe_grid[cpy + 1][cpx], Ground):
                    pipe_grid[cpy + 1][cpx].in_loop = direction == D.WEST

            elif current_pipe.shape == NE_SHAPE:
                if 0 < cpx and isinstance(pipe_grid[cpy][cpx - 1], Ground):
                    pipe_grid[cpy][cpx - 1].in_loop = direction == D.NORTH

                if cpx < len(pipe_grid[0]) - 1 and isinstance(pipe_grid[cpy][cpx + 1], Ground):
                    pipe_grid[cpy][cpx + 1].in_loop = direction == D.EAST

                if 0 < cpy and isinstance(pipe_grid[cpy - 1][cpx], Ground):
                    pipe_grid[cpy - 1][cpx].in_loop = direction == D.EAST

                if cpy < len(pipe_grid) - 1 and isinstance(pipe_grid[cpy + 1][cpx], Ground):
                    pipe_grid[cpy + 1][cpx].in_loop = direction == D.NORTH

            if direction == D.NORTH and current_pipe.north != None:
                current_pipe = current_pipe.north

            elif direction == D.EAST and current_pipe.east != None:
                current_pipe = current_pipe.east

            elif direction == D.SOUTH and current_pipe.south != None:
                current_pipe = current_pipe.south

            elif direction == D.WEST and current_pipe.west != None:
                current_pipe = current_pipe.west


class Ground():
    def __init__(self, x, y) -> None:
        self.x = x
        self.y = y
        self.in_loop = None

    def __eq__(self, __o: object) -> bool:
        return (
            isinstance(__o, Ground)
            and self.x == __o.x
            and self.y == __o.y
        )

    def __str__(self) -> str:
        return f'{self.x}, {self.y}'


def print_pipes(pipe_grid, pos=None, reverse=False):
    for y,row in enumerate(pipe_grid):
        row_str = ""
        for x,node in enumerate(row):
            if (y,x) == pos:
                row_str += "X"
            elif isinstance(node, Pipe) and node.main_loop:
                row_str += node.shape
            elif isinstance(node, Pipe):
                row_str += " "
            else:
                if node.in_loop == None:
                    row_str += "."
                elif node.in_loop:
                    if reverse:
                        row_str += "O"
                    else:
                        row_str += "I"
                elif not node.in_loop:
                    if reverse:
                        row_str += "I"
                    else:
                        row_str += "O"
        print(row_str)


def dijkstra(grid, start):
    dist_heap = [start]
    visited = set()
    in_loop = None

    while len(dist_heap):
        current = heapq.heappop(dist_heap)
        if current in visited:
            continue
        visited.add(current)

        for n in get_neighbors(grid, current[1], current[0], True):
            nx, ny = n

            if isinstance(grid[ny][nx], Ground):
                if grid[ny][nx].in_loop != None:
                    in_loop = grid[ny][nx].in_loop
                heapq.heappush(dist_heap, (ny, nx))

    for x, y in visited:
        grid[x][y].in_loop = in_loop


def parse_pipes(data):
    pipe_grid = []
    for y, row in enumerate(data):
        pipe_row = []
        for x, node in enumerate(row):
            if node == ".":
                pipe_row.append(Ground(x, y))

            elif node == START:
                start_pipe = Pipe(x, y, node)
                pipe_row.append(start_pipe)

            else:
                pipe_row.append(Pipe(x, y, node))

        pipe_grid.append(pipe_row)

    start_pipe.set_start_shape(pipe_grid)

    for row in pipe_grid:
        for pipe in row:
            if isinstance(pipe, Pipe):
                pipe.set_neighbors(pipe_grid)

    return pipe_grid, start_pipe


def part1(data, test=False) -> str:
    _, start_pipe = parse_pipes(data)
    result = start_pipe.trace_pipe()
    return str(result)

def part2(data, test=False) -> str:
    pipe_grid, start_pipe = parse_pipes(data)
    start_pipe.trace_pipe()

    for y,row in enumerate(pipe_grid):
        for x,node in enumerate(row):
            if isinstance(node, Pipe) and not node.main_loop:
                pipe_grid[y][x] = Ground(x, y)

    start_pipe.map_loop(pipe_grid)

    for y,row in enumerate(pipe_grid):
        for x,node in enumerate(row):
            if isinstance(node, Ground) and node.in_loop == None:
                dijkstra(pipe_grid, (y, x))

    #print_pipes(pipe_grid, reverse=pipe_grid[0][0].in_loop)

    in_loop_count = 0
    out_loop_count = 0
    for row in pipe_grid:
        for node in row:
            if isinstance(node, Ground):
                if node.in_loop:
                    in_loop_count += 1
                else:
                    out_loop_count += 1

    if pipe_grid[0][0].in_loop:
        result = out_loop_count
    else:
        result = in_loop_count

    return str(result)
