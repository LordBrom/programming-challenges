
class Comp():
    def __init__(self, prog, a, b=0, c=0) -> None:
        self.reg = {
            'A': a,
            'B': b,
            'C': c
        }
        self.prog = prog
        self.pointer = 0
        self.output = []
        self.debug = False

    def __str__(self) -> str:
        return str(self.reg)

    def out(self):
        return ','.join(self.output)

    def done(self):
        return self.pointer >= len(self.prog)

    def combo(self, operand):
        if operand <= 3 or operand == 7:
            return operand
        r = ['A', 'B', 'C']
        return self.reg[r[operand - 4]]


    def step(self):
        opcode = self.prog[self.pointer]
        operand = self.prog[self.pointer + 1]

        if self.debug:
            print(opcode, operand)

        if opcode == 0:
            num = self.reg['A']
            pow = self.combo(operand)
            if self.debug:
                print("A = A[" + str(num) + "] / " + str(2 ** pow))
            self.reg['A'] = num // 2 ** pow
            if self.debug:
                print("=", self.reg)

        elif opcode == 1:
            if self.debug:
                print("B = B[" + str(self.reg['B']) + "] XOR " + str(operand))
            self.reg['B'] = self.reg['B'] ^ operand
            if self.debug:
                print("=", self.reg)

        elif opcode == 2:
            if self.debug:
                print("B = B[" + str(self.combo(operand)) + "] % 8")
            self.reg['B'] = self.combo(operand) % 8
            if self.debug:
                print("=", self.reg)

        elif opcode == 3:
            if self.debug:
                print("jump")
            if self.reg['A'] != 0:
                self.pointer = operand
                self.pointer -= 2

        elif opcode == 4:
            if self.debug:
                print("B = B[" + str(self.reg['B']) + "] XOR C[" + str(self.reg['B']))
            self.reg['B'] = self.reg['B'] ^ self.reg['C']
            if self.debug:
                print("=", self.reg)

        elif opcode == 5:
            if self.debug:
                print("output", str(self.combo(operand) % 8))
            self.output.append(str(self.combo(operand) % 8))

        elif opcode == 6:
            num = self.reg['A']
            den = self.combo(operand)
            if self.debug:
                print("B = A[" + str(num) + "] / " + str(den))
            self.reg['B'] = num // 2 ** den
            if self.debug:
                print("=", self.reg)

        elif opcode == 7:
            num = self.reg['A']
            den = self.combo(operand)
            if self.debug:
                print("C = A[" + str(num) + "] / " + str(den))
            self.reg['C'] = num // 2 ** den
            if self.debug:
                print("=", self.reg)

        self.pointer += 2


def quick_comp(val):
    a_part = (val % 8) ^ 1
    return ((a_part ^ (val >> a_part)) ^ 5 ) % 8, val // 8


def parse_input(data):
    a = int(data.pop(0).split(": ")[1])
    data.pop(0)
    data.pop(0)
    data.pop(0)
    prog = [int(x) for x in data.pop(0).split(": ")[1].split(",")]
    return prog, a


def part1(data, test=False) -> str:
    prog, a = parse_input(data)
    comp =  Comp(prog, a);
    while not comp.done():
        comp.step()
    return str(comp.out())


def part2(data, test=False) -> str:
    prog, _ = parse_input(data)

    mults = []
    new_mults = [0]
    for _,p in enumerate(reversed(prog)):
        mults = new_mults.copy()
        new_mults = []
        for m in mults:
            base_a = (8) * m
            for j in range(8):
                a = base_a + j
                output,_ = quick_comp(a)
                if output == p:
                    new_mults.append(a)

    return str(min(new_mults))
