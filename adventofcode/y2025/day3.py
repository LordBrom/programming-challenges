
def largest_jolt(line, length = 12, index = 0):
    if index == length:
        return ''

    digit = 0
    pos = 0
    for i in range(len(line) - (length - (index + 1))):
        if line[i] > digit:
            digit = line[i]
            pos = i

    return str(digit) + largest_jolt(line[pos + 1:], length, index + 1)


def part1(data, test=False) -> str:
    result = 0
    for line in data:
        result += int(largest_jolt([int(x) for x in line], 2, 0))
    return str(result)


def part2(data, test=False) -> str:
    result = 0
    for line in data:
        result += int(largest_jolt([int(x) for x in line], 12, 0))
    return str(result)
