
from copy import deepcopy

class Comp():
    def __init__(self, name) -> None:
        self.name = name
        self.links = []

    def __str__(self) -> str:
        return self.name

    def __eq__(self, value: object) -> bool:
        return isinstance(value, Comp) and value.name == self.name

    def link_comp(self, other: 'Comp'):
        self.links.append(other)
        other.links.append(self)

    def get_sets(self):
        sets = []

        for i,l in enumerate(self.links):
            for c in l.links:
                if self in c.links:
                    s = [self.name, l.name, c.name]
                    s.sort()
                    s_n = ''.join(s)
                    if s_n in sets:
                        continue
                    sets.append(s_n)
        return sets

    def get_big_set(self, comps, group = []):

        for c in group:
            if not comps[c] in self.links:
                return False, []
        group.append(self.name)

        for l in self.links:
            if not l in group:
                c, n_g = l.get_big_set(comps, deepcopy(group))
                if c and len(n_g) > len(group):
                    group = n_g

        return True, group





def parse_input(data):
    comps = {}

    for line in data:
        s_l = line.split("-")
        if not s_l[0] in comps:
            comps[s_l[0]] = Comp(s_l[0])
        if not s_l[1] in comps:
            comps[s_l[1]] = Comp(s_l[1])

        comps[s_l[0]].link_comp(comps[s_l[1]])

    return comps


def part1(data, test=False) -> str:
    result = 0

    comps = parse_input(data)
    sets = set()
    for n in comps:
        if n[0] == 't':
            for s in comps[n].get_sets():
                sets.add(s)

    return str(len(sets))


def part2(data, test=False) -> str:
    comps = parse_input(data)

    best_group = []

    checked = []
    for comp in comps:
        for c in checked:
            if c in comps[comp].links:
                continue
        checked.append(comp)
        check, group = comps[comp].get_big_set(comps, [])

        if check and len(group) > len(best_group):
            best_group = group

    best_group.sort()
    return str(','.join(best_group))
