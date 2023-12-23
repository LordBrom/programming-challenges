from aoc import least_common_multiple
import re

LOW = 1
HIGH = 2

class Module():
    def __init__(self, name, cast_to, type) -> None:
        self.name = name
        self.type = type
        self.cast_to = cast_to

        self.status = 0
        self.inputs = {}

        self.low_pulses = 0
        self.high_pulses = 0

    def __str__(self) -> str:
        return self.name

    def send_pulse(self, modules, pulse = None, look_for = None):
        new_pulse = LOW
        if self.type == "%":
            if pulse == LOW:
                if self.status == 0:
                    new_pulse = HIGH
                    self.status = 1
                else:
                    new_pulse = LOW
                    self.status = 0
            else:
                return [], False

        elif self.type == "&":
            new_pulse = LOW
            for inp in self.inputs:
                if self.inputs[inp] == LOW:
                    new_pulse = HIGH
                    break

        sent_to = []
        if self.name == look_for and new_pulse == HIGH:
            return [], True

        for target in self.cast_to:
            if new_pulse == LOW:
                self.low_pulses += 1
            else:
                self.high_pulses += 1

            if not target in modules:
                continue

            if modules[target].type == "&":
                modules[target].inputs[self.name] = new_pulse
            sent_to.append((target, new_pulse))

        return sent_to, False

def parse_input(data):
    modules = {}
    re_str = "([a-zA-Z%&]+) -> ([a-z, ]+)"
    for line in data:
        re_result = re.search(re_str, line)
        if re_result.group(1) == "broadcaster":
            name = re_result.group(1)
            type = ""
            cast_to = re_result.group(2).split(", ")
        else:
            name = re_result.group(1)[1:]
            type = re_result.group(1)[0]
            cast_to = re_result.group(2).split(", ")
        new_module = Module(name, cast_to, type)
        modules[new_module.name] = new_module

    for module in modules:
        for target in modules[module].cast_to:
            if not target in modules:
                continue
            modules[target].inputs[module] = LOW

    return modules

def part1(data, test=False) -> str:
    modules = parse_input(data)

    rounds = 1000
    for _ in range(rounds):
        queue = [('broadcaster', LOW)]
        while len(queue):
            next, pulse = queue.pop(0)
            new, _ = modules[next].send_pulse(modules, pulse)
            if new != None:
                for n in new:
                    queue.append(n)

    low = rounds
    high = 0
    for module in modules:
        low += modules[module].low_pulses
        high += modules[module].high_pulses

    return str(low * high)


def part2(data, test=False) -> str:
    modules = parse_input(data)

    nums = []
    for target in ['tx', 'dd', 'nz', 'ph']:
        index = 0
        while True:
            index += 1
            queue = [('broadcaster', LOW)]
            while len(queue):
                next, pulse = queue.pop(0)
                new, done = modules[next].send_pulse(modules, pulse, target)
                if done:
                    nums.append(index)
                    break
                for n in new:
                    queue.append(n)
            if done:
                break

    return str(least_common_multiple(nums))
