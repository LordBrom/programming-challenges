import os
from math import gcd, dist
from enum import Enum
from colorama import Fore, Style
from typing import Dict

import time



class Directions(Enum):
    NORTH = "N"
    SOUTH = "S"
    EAST = "E"
    WEST = "W"

    @staticmethod
    def turn_left(dir):
          if dir == Directions.NORTH:
               return Directions.WEST
          if dir == Directions.SOUTH:
               return Directions.EAST
          if dir == Directions.EAST:
               return Directions.NORTH
          if dir == Directions.WEST:
               return Directions.SOUTH

    @staticmethod
    def turn_right(dir):
          if dir == Directions.NORTH:
               return Directions.EAST
          if dir == Directions.SOUTH:
               return Directions.WEST
          if dir == Directions.EAST:
               return Directions.SOUTH
          if dir == Directions.WEST:
               return Directions.NORTH

    @staticmethod
    def turn_around(dir):
          if dir == Directions.NORTH:
               return Directions.SOUTH
          if dir == Directions.SOUTH:
               return Directions.NORTH
          if dir == Directions.EAST:
               return Directions.WEST
          if dir == Directions.WEST:
               return Directions.EAST

    @staticmethod
    def get_character(dir):
        if dir == Directions.NORTH:
            return "^"
        if dir == Directions.SOUTH:
            return "v"
        if dir == Directions.EAST:
            return ">"
        if dir == Directions.WEST:
            return "<"

    @staticmethod
    def get_direction(dir: str):
        if dir in ["^", "w"]:
            return Directions.NORTH
        if dir in ["v", "s"]:
            return Directions.SOUTH
        if dir in [">", "d"]:
            return Directions.EAST
        if dir in ["<", "a"]:
            return Directions.WEST

    @staticmethod
    def next_step(dir, pos):
        if dir == Directions.NORTH:
            return (pos[0] - 1, pos[1])
        elif dir == Directions.SOUTH:
            return (pos[0] + 1, pos[1])
        elif dir == Directions.EAST:
            return (pos[0], pos[1] + 1)
        elif dir == Directions.WEST:
            return (pos[0], pos[1] - 1)


class Direction():
    def __init__(self, dir = Directions.NORTH) -> None:
        self.dir = dir

    def __str__(self) -> str:
        return str(self.dir)

    def __hash__(self):
        return hash(self.dir)

    def __eq__(self, __o: object) -> bool:
        return (isinstance(__o, Direction) and self.dir == __o.dir) or (isinstance(__o, Directions) and self.dir == __o)

    def turn_left(self):
        self.dir = Directions.turn_left(self.dir)

    def turn_right(self):
        self.dir = Directions.turn_right(self.dir)

    def turn_around(self):
        self.dir = Directions.turn_around(self.dir)

    def next_step(self, pos):
        if self.dir == Directions.NORTH:
            return [pos[0] - 1, pos[1]]
        elif self.dir == Directions.SOUTH:
            return [pos[0] + 1, pos[1]]
        elif self.dir == Directions.EAST:
            return [pos[0], pos[1] + 1]
        elif self.dir == Directions.WEST:
            return [pos[0], pos[1] - 1]


def manhattan_distance(point1: tuple, point2: tuple) -> float:
    if len(point1) != len(point2):
        raise Exception("The 2 points require the same number of coords")
    result = 0
    for i in range(len(point1)):
        result += abs(point1[i] - point2[i])
    return result

def least_common_multiple(nums):
    lcm = 1

    for num in nums:
        lcm = lcm*num//gcd(lcm, num)

    return lcm

def binToDec(n):
    return int(n,2)
def decToBin(n, l=0 ):
    b = bin(n)[2:]
    while len(b) < l:
        b = "0" + b
    return
def hexToBin(n, l=8 ):
    return bin(int(n, 16))[2:].zfill(l)


def get_neighbors(grid, x: int = None, y: int = None, pos = None, diagonal: bool = False):
    adjacent = [(-1, 0), (0, 1), (1, 0), (0, -1)]
    if diagonal:
        adjacent = [(-1, -1), (-1, 0), (-1, 1), (0, 1), (1, 1), (1, 0), (1,-1), (0, -1)]
    neighbors = []
    if x == None and y == None and pos != None:
        x = pos[0]
        y = pos[1]
    for dx, dy in adjacent:
        nx, ny = x + dx, y + dy
        if is_in_grid(grid, nx, ny):
            neighbors.append((nx, ny))
    return neighbors

def get_neighbors_touple(grid, x, y, z):
    adjacent = [(-1, 0, 0), (0, 1, 0), (1, 0, 0), (0, -1, 0), \
                (-1, 0, -1), (0, 1, -1), (1, 0, -1), (0, -1, -1), \
                (-1, 0, 1), (0, 1, 1), (1, 0, 1), (0, -1, 1)]
    neighbors = []
    for dx, dy, dz in adjacent:
        nx, ny, nz = x + dx, y + dy, z + dz
        if 0 <= nx < len(grid[0]) and 0 <= ny < len(grid) and 0 <= nz < len(grid):
            neighbors.append((nx, ny, nz))
    return neighbors

def is_in_grid(grid, x: int, y: int):
    return 0 <= x < len(grid) and 0 <= y < len(grid[0])


class Point:
    def __init__(self, x: int, y: int, z: int = 0) -> None:
        self.x = x
        self.y = y
        self.z = z

    def __str__(self) -> str:
        return f"{self.x}, {self.y}, {self.z}"

    def __eq__(self, __o: object) -> bool:
        return (
            isinstance(__o, Point)
            and self.x == __o.x
            and self.y == __o.y
            and self.z == __o.z
        )

    def __hash__(self):
        return hash((self.x, self.y, self.z))
        # return hash(self.x * 10000 + self.y * 100 + self.z)

    def as_tuple(self) -> tuple:
        return (self.x, self.y, self.z)

    def add_point(self, other: "Point") -> None:
        self.x += other.x
        self.y += other.y
        self.z += other.z

    def dist_to_point(self, other: "Point") -> float:
        return dist(self.as_tuple(), other.as_tuple())

    def manhattan_dist_to_point(self, other: "Point") -> float:
        return manhattan_distance(self.as_tuple(), other.as_tuple())

class AoC_Base():
    def __init__(self, data, day = ""):
        self.day = day
        self.outFile = None

    def part1(self):
        return "Not Implemented"

    def part2(self):
        return "Not Implemented"

    def output(self, str):
        if self.outFile == None:
            self.create_output()
        self.outFile.write(str + "\n")

    def create_output(self):
        if not os.path.exists("output"):
            os.makedirs("output")

        self.outFile = open(f"output/day{self.day}.out", "w")

def print_grid(grid, path=[], pos=None, dir=None, floor=".", side_to_center=10):
    os.system('cls' if os.name == 'nt' else 'clear')
    if pos == None:
        r_range = range(min(len(grid), (side_to_center * 2 + 1)))
        c_range = range(min(len(grid[0]), (side_to_center * 2 + 1)))
    else:
        r_start = max(0, pos[0] - side_to_center)
        c_start = max(0, pos[1] - side_to_center)

        r_end = min(r_start + (side_to_center * 2 + 1), len(grid))
        c_end = min(c_start + (side_to_center * 2 + 1), len(grid[0]))

        r_range = range(r_start, r_end)
        c_range = range(c_start, c_end)

    for r in r_range:
        out_str = ''
        for c in c_range:
            if pos != None and dir != None and [r,c] == list(pos):
                out_str += Fore.GREEN + Directions.get_character(dir)

            elif pos != None and [r,c] == list(pos):
                out_str += Fore.GREEN + 'O'

            elif (r,c) in path or [r,c] in path:
                out_str += Fore.YELLOW + 'X'

            elif grid[r][c] == floor:
                out_str += Fore.WHITE + str(grid[r][c])

            elif grid[r][c] == True:
                out_str += Fore.WHITE + "."

            elif grid[r][c] == False:
                out_str += Fore.RED + "#"

            else:
                out_str += Fore.RED + str(grid[r][c])
            out_str += ' '

        out_str += Style.RESET_ALL
        print(out_str)


class Spans():
    def __init__(self):
        self.spans = []

    def add_span(self, span_start, span_end):
        new_span = [span_start, span_end]

        to_remove = []
        for i in range(len(self.spans)):
            if self.spans[i][0] <= new_span[0] <= self.spans[i][1] \
                or self.spans[i][1] >= new_span[1] >= self.spans[i][0] \
                or new_span[0] <= self.spans[i][0] <= new_span[1] \
                or new_span[1] >= self.spans[i][1] >= new_span[0]:
                    new_span[0] = min(new_span[0], self.spans[i][0])
                    new_span[1] = max(new_span[1], self.spans[i][1])
                    to_remove.append(i)

        for p in to_remove[::-1]:
            self.spans.pop(p)

        self.spans.append(new_span)

class Grid():
    def __init__(self, data: list, map: Dict = {"#": True, ".": False}):
        self.map = map
        self.reverse_map = {v: k for k, v in map.items()}
        self.grid = [[map[x] for x in row] for row in data]
        self.height = len(self.grid)
        self.width = len(self.grid[0])

    def __str__(self) -> str:
        output = ""
        for row in self.grid:
            output += "".join([self.reverse_map[x] for x in row])
            output += "\n"
        return output

    def get_pos(self, row, col, error_outside=False):
        if not self.is_in_grid(row, col):
            if error_outside:
                raise Exception(f"position ({row},{col}) is outside the grid. Grid size: {self.height}x{self.width}")
            else:
                return None
        return self.grid[row][col]

    def is_in_grid(self, row, col):
        return 0 <= row < len(self.grid) and 0 <= col < len(self.grid[0])


