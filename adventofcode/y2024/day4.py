
from aoc import get_neighbors, is_in_grid

def part1(data, test=False) -> str:
    result = 0
    for r in range(len(data)):
        for c in range(len(data[r])):
            if data[r][c] == "X":
                neighbors = get_neighbors(data, r, c, diagonal = True)
                for n in neighbors:
                    if data[n[0]][n[1]] == "M":
                        r_dir = (n[0] - r)
                        c_dir = (n[1] - c)
                        a_r = n[0] + r_dir
                        a_c = n[1] + c_dir
                        if is_in_grid(data, a_r, a_c) and data[a_r][a_c] == "A":
                            s_r = n[0] + r_dir * 2
                            s_c = n[1] + c_dir * 2
                            if is_in_grid(data, s_r, s_c) and data[s_r][s_c] == "S":
                                result += 1

    return str(result)


def part2(data, test=False) -> str:
    result = 0
    for r in range(len(data)):
        for c in range(len(data[r])):
            if data[r][c] == "A":
                m_pos = None
                s_pos = None
                neighbors = get_neighbors(data, r,c, diagonal = True)
                for n in neighbors:
                    if n[0] == r or n[1] == c:
                        continue
                    if data[n[0]][n[1]] == "M":
                        if m_pos == None:
                            m_pos = n
                        else:
                            if m_pos[0] != n[0] and m_pos[1] != n[1]:
                                continue
                            m_pos = 'good'
                    if data[n[0]][n[1]] == "S":
                        if s_pos == None:
                            s_pos = n
                        else:
                            if s_pos[0] != n[0] and s_pos[1] != n[1]:
                                continue
                            s_pos = 'good'
                if s_pos == 'good' and m_pos == 'good':
                    result += 1

    return str(result)


