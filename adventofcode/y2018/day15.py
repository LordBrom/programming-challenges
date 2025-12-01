from aoc import get_neighbors, is_in_grid, print_grid, manhattan_distance
import heapq
import os


class Unit:
    def __init__(self, id, team, pos, f_units, e_units, board) -> None:
        self.id = id
        self.team = team
        self.pos = pos
        self.f_units = f_units
        self.e_units = e_units
        self.board = board
        self.health = 200
        self.attack = 3

    def __str__(self) -> str:
        return self.team + " " + str(self.health) + " " + str(self.pos)

    def __lt__(self, __o: object) -> bool:
        if not isinstance(__o, Unit):
            raise
        if self.pos[0] == __o.pos[0]:
            return self.pos[1] < __o.pos[1]
        return self.pos[0] < __o.pos[0]

    def all_unit_pos(self):
        return [u.pos for u in self.f_units if u.health > 0] + [u.pos for u in self.e_units if u.health > 0]

    def get_e_pos(self):
        e_unit_pos = {}
        for e_unit in self.e_units:
            if e_unit.health > 0:
                e_unit_pos[e_unit.pos] = e_unit
        return e_unit_pos

    def get_mov_target(self):
        heap = [(0, self.pos)]
        visited = set()
        range = 0
        targets = []
        all_units = self.all_unit_pos()
        e_unit_pos = self.get_e_pos()
        unit_dist = {}

        while heap:
            dist, current = heapq.heappop(heap)

            if current in visited:
                continue
            visited.add(current)
            if len(targets) > 0 and dist > range:
                continue

            for n in get_neighbors(self.board, pos=current):

                if n in e_unit_pos:
                    targets.append(e_unit_pos[n])
                    if DEBUG:
                        print(str(e_unit_pos[n]))
                    unit_dist[e_unit_pos[n].id] = dist
                    range = dist
                    continue
                if n in all_units or not self.board[n[0]][n[1]]:
                    continue
                heapq.heappush(heap, (dist + 1, n))
        if len(targets) > 0:
            targets.sort()
            return targets[0], unit_dist[targets[0].id]
        return None, None

    def get_attack_target(self):
        in_range = []
        e_unit_pos = self.get_e_pos()
        for n in get_neighbors(self.board, pos = self.pos):
            if n in e_unit_pos:
                in_range.append(e_unit_pos[n])
        if len(in_range) > 0:
            sorted_by_health = sorted(in_range, key=lambda unit: unit.health)
            lowest = [u for u in sorted_by_health if u.health == sorted_by_health[0].health]
            lowest.sort()
            return lowest[0]

    def take_turn(self):
        if len([u for u in self.e_units if u.health > 0]) == 0:
            return False
        atk_target = self.get_attack_target()

        if atk_target == None:
            if DEBUG:
                print_board(self.board, 0, self.f_units, self.e_units)
                print(self.pos)
            mov_target, dist = self.get_mov_target()
            if DEBUG:
                print(str(mov_target), dist)
                input()
            if mov_target != None:
                path = get_paths(self.board, self.pos, mov_target.pos, self.all_unit_pos(), dist, [], None)
                if path != None:
                    self.pos = path[1]
                    atk_target = self.get_attack_target()

        if atk_target != None:
            atk_target.health -= self.attack

        return True

DEBUG = False

def get_paths(board, pos, target_pos, blocks, max_len, path=[], best=None):
    path.append(pos)
    if best != None and len(path) > len(best):
        return None
    if best != None and len(path) + manhattan_distance(pos, target_pos) > len(best):
        return None
    if len(path) > max_len + 2:
        return None
    if DEBUG:
        print_grid(board, path + [target_pos], pos)
        print(max_len, len(path))
        input()
    if pos == target_pos:
        return path
    for n in get_neighbors_direction(board, pos, target_pos):
        if n in path:
            continue
        if (n != target_pos and n in blocks) or not board[n[0]][n[1]]:
            continue

        check = get_paths(board, n, target_pos, blocks, max_len, path.copy(), best)
        if check == None:
            continue
        elif best == None:
            best = check
        elif len(check) > len(best):
            continue
        elif len(check) < len(best):
            best = check
        elif len(check) == len(best):
            for i,c in enumerate(check):
                if c[0] == best[i][0]:
                    if c[1] < best[i][1]:
                        best = check
                        break
                elif c[0] < best[i][0]:
                        best = check
                        break
    return best


def get_neighbors_direction(grid, pos, end):
    adjacent = [(-1, 0), (0, 1), (1, 0), (0, -1)]

    neighbors = []
    x = pos[0]
    y = pos[1]
    for dx, dy in adjacent:
        nx, ny = x + dx, y + dy
        if is_in_grid(grid, nx, ny):
            neighbors.append( (manhattan_distance((nx, ny), end), (nx, ny)) )

    neighbors.sort(key = lambda unit: unit[0])
    return [x for _,x in neighbors]

def parse_input(data):
    board = []
    elfs = []
    gobs = []
    unit_count = 0
    for r in range(len(data)):
        row = []
        for c in range(len(data[r])):
            if data[r][c] == "#":
                row.append(False)
            else:
                row.append(True)
                if data[r][c] == "E":
                    unit_count += 1
                    elfs.append(Unit(unit_count, "E", (r, c), elfs, gobs, board))
                elif data[r][c] == "G":
                    unit_count += 1
                    gobs.append(Unit(unit_count, "G", (r, c), gobs, elfs, board))
        board.append(row)
    return board, elfs, gobs

def print_grid2(board, elfs, gobs):
    os.system('cls' if os.name == 'nt' else 'clear')
    for r in range(len(board)):
        out_str = ""
        stats_str = ""
        for c in range(len(board[r])):
            if not board[r][c]:
                out_str += "#"
            elif (r, c) in elfs:
                out_str += "E"
                stats_str += str(elfs[(r, c)]).split("(")[0] + " "
            elif (r, c) in gobs:
                out_str += "G"
                stats_str += str(gobs[(r, c)]).split("(")[0] + " "
            else:
                out_str += "."
        print(out_str, stats_str)

def print_board(board, turns, elfs, gobs):
    elf_map = {}
    for e in elfs:
        elf_map[e.pos] = e
    gob_map = {}
    for g in gobs:
        gob_map[g.pos] = g

    print_grid2(board, elf_map, gob_map)
    print('round', str(turns))
    input()

def part1(data, test=False) -> str:
    board, elfs, gobs = parse_input(data)
    all_units = elfs + gobs
    turns = 0
    global DEBUG

    print_board(board, turns, elfs, gobs)

    while True:
        all_units.sort()
        for unit in all_units:
            if unit.health <= 0:
                continue
            #if unit.pos == (18, 3):
            #    DEBUG = True

            if not unit.take_turn():
                remaining_health = sum([u.health for u in all_units if u.health > 0])
                print_board(board, turns, elfs, gobs)
                print(remaining_health, turns)
                return str(remaining_health * turns)

        turns += 1
        print("turn", turns, "done")
        print_board(board, turns, elfs, gobs)


def part2(data, test=False) -> str:
    return "not implemented"
