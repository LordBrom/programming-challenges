import re
import typing
import heapq
from itertools import combinations

class ChipType:
    def __init__(self, name, letter) -> None:
        self.name = name
        self.letter = letter
        self.chipFloor: typing.Optional[int] = None
        self.genFloor: typing.Optional[int] = None

    def __eq__(self, __o: object) -> bool:
        return isinstance(__o, ChipType) and self.name == __o.name

    def getChipShortName(self):
        return self.letter + "M"

    def getGenShortName(self):
        return self.letter + "G"

    def isCharged(self):
        return self.chipFloor == self.genFloor


class Building:
    def __init__(self, floorData) -> None:
        reStr = "a ([a-z]+)(?:-compatible|) (microchip|generator)"
        self.elevator = 0
        self.floors = 4
        # self.floorObjects = []
        self.chipTypes: typing.Dict[str, ChipType] = {}
        letterIndex = 0
        for f in range(4):
            reResult = re.findall(reStr, floorData[f])
            for res in reResult:
                if not res[0] in self.chipTypes:
                    self.chipTypes[res[0]] = ChipType(
                        res[0], chr(letterIndex + 97).upper()
                    )
                    letterIndex += 1

                if res[1][0] == "m":
                    self.chipTypes[res[0]].chipFloor = f
                else:
                    self.chipTypes[res[0]].genFloor = f

    def __str__(self) -> str:
        result = ""
        for f in reversed(range(self.floors)):
            result += "\nF{} ".format(f + 1)
            if self.elevator == f:
                result += "E  "
            else:
                result += ".  "
            for ct in self.chipTypes:
                chipType = self.chipTypes[ct]

                if chipType.genFloor == f:
                    result += " {} ".format(chipType.getGenShortName())
                else:
                    result += " .  "

                if chipType.chipFloor == f:
                    result += " {} ".format(chipType.getChipShortName())
                else:
                    result += " .  "
            pass
        return result

    def moveElevator(self, moveUp=True):
        startFloor = self.elevator
        if moveUp and startFloor == 3:
            return False
        if not moveUp and startFloor == 0:
            return False

        # if objectOne.floor != startFloor or objectTwo.floor != startFloor:
        #    return False

def check(floor):
    if not floor or floor[-1] < 0:
        return True
    return all(-chip in floor for chip in floor if chip < 0)

def move(objs):
    dist_heap = [(0, (0, objs))]
    cost = {(0, objs): 0}

    while dist_heap:
        _, current = heapq.heappop(dist_heap)
        floor, floors = current
        if floor == 3 and all(len(f) == 0 for f in floors[:-1]):
            return cost[current]

        moves = list(combinations(floors[floor], 2)) + list(combinations(floors[floor], 1))
        directions = [dir for dir in [-1, 1] if 0 <= floor + dir < 4]
        for move in moves:
            for direction in directions:
                new_floors = list(floors)
                new_floors[floor] = tuple(x for x in floors[floor] if x not in move)
                new_floors[floor + direction] = tuple(sorted(floors[floor + direction] + move))

                if not check(new_floors[floor]) or not check(new_floors[floor + direction]):
                    continue

                next = (floor + direction, tuple(new_floors))
                new_cost = cost[current] + 1
                if not next in cost or new_cost < cost[next]:
                    cost[next] = new_cost
                    priority = new_cost - len(new_floors[3]) * 10
                    heapq.heappush(dist_heap, (priority, next))


def parse_input(data):
    elems = {}
    reStr = "a ([a-z]+)(?:-compatible|) (microchip|generator)"
    i = 0
    floor_objects = []
    for line in data:
        floor = []
        reResult = re.findall(reStr, line)
        for r in reResult:
            if not r[0] in elems:
                i += 1
                elems[r[0]] = i
            if r[1] == 'generator':
                floor.append(i * -1)
            else:
                floor.append(i)
        floor.sort()
        floor_objects.append(tuple(floor))
    return tuple(floor_objects)

def part1(data, test=False) -> str:
    #building = Building(data)
    objs = parse_input(data)
    #print(move(objs))













    # hardcoded input
    curium, plutonium, promethium, ruthenium, cobalt, elerium, dilithium = 1, 2, 3, 4, 5, 6, 7
    initial = (0, (
        tuple(sorted((promethium, -promethium))),
        tuple(sorted((-cobalt, -curium, -ruthenium, -plutonium,))),
        tuple(sorted((cobalt, curium, ruthenium, plutonium,))),
        ()
    ))

    #initial = (0, (
    #    tuple(sorted((hydrogen, lithium))),
    #    tuple(sorted((-hydrogen,))),
    #    tuple(sorted((-lithium,))),
    #    ()
    #))
    print(initial)

    #initial = (0, objs)

    def correct(floor):
        if not floor or floor[-1] < 0: # no generators
            return True
        return all(-chip in floor for chip in floor if chip < 0)

    frontier = []
    heapq.heappush(frontier, (0, initial))
    cost_so_far = {initial: 0}

    while frontier:
        _, current = heapq.heappop(frontier)
        floor, floors = current
        if floor == 3 and all(len(f) == 0 for f in floors[:-1]): # goal!
            break

        directions = [dir for dir in (-1, 1) if 0 <= floor + dir < 4]
        moves = list(combinations(floors[floor], 2)) + list(combinations(floors[floor], 1))
        for move in moves:
            for direction in directions:
                new_floors = list(floors)
                new_floors[floor] = tuple(x for x in floors[floor] if x not in move)
                new_floors[floor+direction] = tuple(sorted(floors[floor+direction] + move))

                if not correct(new_floors[floor]) or not correct(new_floors[floor+direction]):
                    continue

                next = (floor+direction, tuple(new_floors))
                new_cost = cost_so_far[current] + 1
                if next not in cost_so_far or new_cost < cost_so_far[next]:
                    cost_so_far[next] = new_cost
                    priority = new_cost - len(new_floors[3])*10 # silly manually tweakable heuristic factor
                    heapq.heappush(frontier, (priority, next))

    print(cost_so_far[current], current)

    return "not implemented"


def part2(data, test=False) -> str:
    return "not implemented"
