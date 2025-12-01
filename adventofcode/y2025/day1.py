
def part1(data, test=False) -> str:
    dial = 50
    result = 0
    for n in data:
        dir = n[0]
        dist = int(n[1:])
        if dir == "L":
            dial -= dist
        else:
            dial += dist
        dial %= 100
        if dial == 0:
            result += 1
    return str(result)


def part2(data, test=False) -> str:
    dial = 50
    result = 0
    for n in data:
        dir = n[0]
        dist = int(n[1:])
        s_dial = dial
        if dir == "L":
            dial -= dist
        else:
            dial += dist
        result += (dist // 100)
        if dir == "L":
            dial += 100 * (dist // 100)
        else:
            dial -= 100 * (dist // 100)
        if dial > 99 or (dial < 0 and s_dial > 0) or dial == 0:
            result += 1
        dial %= 100
    return str(result)
