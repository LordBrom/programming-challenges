from sys import maxsize
from aoc import Directions as D

NUM_PAD = {
    "A": (3, 2),
    "0": (3, 1),
    "3": (2, 2),
    "2": (2, 1),
    "1": (2, 0),
    "6": (1, 2),
    "5": (1, 1),
    "4": (1, 0),
    "9": (0, 2),
    "8": (0, 1),
    "7": (0, 0),
    "B": (3,0)
}
MOV_PAD = {
    "A": (0, 2),
    "^": (0, 1),
    ">": (1, 2),
    "v": (1, 1),
    "<": (1, 0),
    "B": (0,0)
}

NUM_PAD_MAP = {}

def make_map(depth = 2):
    global NUM_PAD_MAP
    for p1 in NUM_PAD:
        for p2 in NUM_PAD:
            min_move = maxsize
            pos1 = NUM_PAD[p1]
            pos2 = NUM_PAD[p2]
            step1 = get_move_blank(pos1, pos2, NUM_PAD['B'])
            for s_1 in step1:
                step2 = mov_pad(s_1 + "A", MOV_PAD)
                for s_2 in step2:
                    step3 = mov_pad(s_2, MOV_PAD)
                    for s_3 in step3:
                        min_move = min(min_move, len(s_3))

            NUM_PAD_MAP[p1 + "-" + p2] = min_move

def over_blank(pos, move, blank):
    for m in move:
        pos = D.next_step(D.get_direction(m), pos)
        if pos == blank:
            return True
    return False

def mov_pad(code, map):
    pos = map['A']
    inp = ['']
    r = set()
    for num in code:
        new_inp = get_move_blank(pos, map[num], map['B'])
        n_inp = []
        for n in inp:
            for n_i in new_inp:
                n_inp.append(n + n_i + "A")
        inp = n_inp.copy()

        pos = map[num]
    for i in inp:
        r.add(i)
    return r

def get_move_blank(p1, p2, blank):
    m_1 = get_move_blank_1(p1, p2, blank)
    m_2 = get_move_blank_2(p1, p2, blank)
    r = []
    if m_1 != False:
        r.append(m_1)
    if m_2 != False and m_1 != m_2:
        r.append(m_2)
    return r

def get_move_blank_1(p1, p2, blank):
    move = ''
    pos = list(p1)

    for i in range(abs(p1[0] - p2[0])):
        if p1[0] < p2[0]:
            move += 'v'
            pos[0] += 1
        else:
            move += '^'
            pos[0] -= 1
        if pos == list(blank):
            return False

    for i in range(abs(p1[1] - p2[1])):
        if p1[1] < p2[1]:
            move += '>'
            pos[1] += 1
        else:
            move += '<'
            pos[1] -= 1
        if pos == list(blank):
            return False
    return move

def get_move_blank_2(p1, p2, blank):
    move = ''
    pos = list(p1)
    for i in range(abs(p1[1] - p2[1])):
        if p1[1] < p2[1]:
            move += '>'
            pos[1] += 1
        else:
            move += '<'
            pos[1] -= 1
        if pos == list(blank):
            return False

    for i in range(abs(p1[0] - p2[0])):
        if p1[0] < p2[0]:
            move += 'v'
            pos[0] += 1
        else:
            move += '^'
            pos[0] -= 1
        if pos == list(blank):
            return False
    return move

def part1(data, test=False) -> str:

    result = 0
    make_map()

    for code in data:
        num_part = int(code[:-1])
        r = 0
        c = "A"
        for n in code:
            r += NUM_PAD_MAP[c + "-" + n]
            c = n
        result += (r * num_part)

    return str(result)

def part2(data, test=False) -> str:
    result = 0
    return str(result)
