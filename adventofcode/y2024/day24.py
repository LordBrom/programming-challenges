from aoc import binToDec, decToBin
from random import randrange

class Gate():
    def __init__(self, name, val = None) -> None:
        self.name = name
        self.val = val

        self.op = None
        self.inputs = []
        self.in_str = []
        self.temp_inputs = None

    def __str__(self) -> str:
        return self.name + ": " + str(self.val)

    def __eq__(self, value: object) -> bool:
        return isinstance(value, Gate) and value.name == self.name

    def get_val(self, checked = []):
        #print(self.name, self.in_str)
        if self.val != None:
            return self.val
        if self.name in checked:
            return 0
        checked.append(self.name)

        if self.op == "AND":
            val = self.inputs[0].get_val(checked.copy()) == 1 and self.inputs[1].get_val(checked.copy()) == 1
        elif self.op == "OR":
            val = self.inputs[0].get_val(checked.copy()) == 1 or self.inputs[1].get_val(checked.copy()) == 1
        elif self.op == "XOR":
            val = self.inputs[0].get_val(checked.copy()) != self.inputs[1].get_val(checked.copy())

        if val:
            return 1
        else:
            return 0


    def get_inputs(self, include_self = False):
        r = set()
        if include_self:
            r.add(self.name)
        for i in self.inputs:
            r.update(i.get_inputs(True))
        return r

    def get_base_inputs(self):
        r = set()
        if len(self.inputs) == 0:
            r.add(self.name)
        for i in self.inputs:
            r.update(i.get_base_inputs())
        return r

    def swap_inputs(self, other):
        self.inputs, other.inputs = other.inputs, self.inputs
        self.in_str, other.in_str = other.in_str, self.in_str


def get_vals(l, gates):

    zs = [g for g in gates if g[0] == l]
    zs.sort()

    bin_str = ''
    for z in zs:
        bin_str += str(gates[z].get_val([]))

    return bin_str[::-1]


def parse_input(data):
    gates = {}
    line = data.pop(0)
    while len(line) != 0:
        s_l = line.split(": ")
        gates[s_l[0]] = Gate(s_l[0], int(s_l[1]))
        line = data.pop(0)

    for line in data:
        s_l = line.split(" ")
        if not s_l[0] in gates:
            gates[s_l[0]] = Gate(s_l[0])
        if not s_l[2] in gates:
            gates[s_l[2]] = Gate(s_l[2])
        if not s_l[4] in gates:
            gates[s_l[4]] = Gate(s_l[4])

        gates[s_l[4]].op = s_l[1]
        gates[s_l[4]].inputs = [gates[s_l[0]], gates[s_l[2]]]
        gates[s_l[4]].in_str = [s_l[0], s_l[2]]

    return gates

def rand_bin(length = 45):
    r = ""
    for _ in range(length):
        r += str(randrange(2))
    return r



def part1(data, test=False) -> str:
    result = 0

    gates = parse_input(data)
    bin_str = get_vals("z", gates)

    return str(binToDec(bin_str))


def part2(data, test=False) -> str:
    result = []
    gates = parse_input(data)
    y_bin = get_vals("y", gates)
    x_bin = get_vals("x", gates)
    #input()

    target = binToDec(y_bin) + binToDec(x_bin)
    target_bin = decToBin(target)


    return str(result)
