
import re

class Machine():
    def __init__(self, input, prize_offset=0) -> None:
        re_buttons = "Button .: X\+([0-9]+), Y\+([0-9]+)"
        re_prize = "Prize: X=([0-9]+), Y=([0-9]+)"

        re_result = re.search(re_buttons, input[0])
        self.a_button = [int(re_result.group(1)), int(re_result.group(2))]

        re_result = re.search(re_buttons, input[1])
        self.b_button = [int(re_result.group(1)), int(re_result.group(2))]

        re_result = re.search(re_prize, input[2])
        self.prize = [int(re_result.group(1)) + prize_offset, int(re_result.group(2)) + prize_offset]

    def get_prize(self):
        spent = 10000
        can_win = False
        for a in range(100):
            for b in range(100):
                if a * self.a_button[0] + b * self.b_button[0] == self.prize[0] and a * self.a_button[1] + b * self.b_button[1] == self.prize[1]:
                    spent = min(spent, (a * 3 + b))
                    can_win = True

        return spent, can_win


def parse_input(data, prize_offset=0):
    r = []
    while len(data):
        new_m = [data.pop(0), data.pop(0), data.pop(0)]
        r.append(Machine(new_m, prize_offset))
        if len(data):
            data.pop(0)

    return r


def part1(data, test=False) -> str:
    machines = parse_input(data)
    result = 0

    for m in machines:
        spent, can_win = m.get_prize()
        if can_win:
            result += spent

    return str(result)


def part2(data, test=False) -> str:
    machines = parse_input(data, 10000000000000)
    result = 0

    for m in machines:
        bot = m.a_button[0] * m.b_button[1] - m.a_button[1] * m.b_button[0]
        if bot == 0:
            continue

        top = (m.prize[0] * m.b_button[1] - m.prize[1] * m.b_button[0])
        a = top // bot
        if a * bot != top:
            continue

        bp = (m.prize[1] - m.a_button[1] * a)
        b = bp // m.b_button[1]

        if b * m.b_button[1] != bp:
            continue

        result += 3 * a + b

    return str(result)
