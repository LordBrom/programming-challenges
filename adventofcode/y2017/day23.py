
class Comp():
    def __init__(self, prog, debug = True, test = False) -> None:
        self.prog = [l.split(" ") for l in prog]
        self.reg = {
            'a': 0,
            'b': 0,
            'c': 0,
            'd': 0,
            'e': 0,
            'f': 0,
            'g': 0,
            'h': 0,
        }
        if not debug:
            self.reg['a'] = 1
        self.mul_count = 0
        self.test = test

    def __str__(self) -> str:
        return str(self.reg)

    def run(self, once=False):
        p = 0

        def get_val(y):
            if y in self.reg:
                return self.reg[y]
            return int(y)

        while not once and 0 <= p < len(self.prog) or once and p < 11:
            op = self.prog[p][0]
            x = self.prog[p][1]
            y = self.prog[p][2]
            if op == "set":
                self.reg[x] = get_val(y)
            elif op == "sub":
                self.reg[x] -= get_val(y)
            elif op == "mul":
                self.reg[x] *= get_val(y)
                self.mul_count += 1
            elif op == "jnz":
                if get_val(x) != 0:
                    p += get_val(y)
                    p -= 1
            p += 1

def part1(data, test=False) -> str:
    comp = Comp(data, test = test)
    comp.run()
    return str(comp.mul_count)


def part2(data, test=False) -> str:
    comp = Comp(data, debug=False, test = test)
    comp.run(once = True)

    result = 0
    for b in range(comp.reg['b'], comp.reg['c'] + 1, 17):
        if any(b % d == 0 for d in range(2, int(b**0.5))):
            result += 1

    return str(result)
