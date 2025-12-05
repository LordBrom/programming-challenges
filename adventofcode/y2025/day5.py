from aoc import Spans

def get_fresh_spans(data):
    fresh = Spans()
    line = data.pop(0)
    while line != "":
        splitLine = line.split("-")
        start = int(splitLine[0])
        end = int(splitLine[1])
        fresh.add_span(start, end)
        line = data.pop(0)
    return fresh, data

def part1(data, test=False) -> str:
    result = 0
    fresh, data = get_fresh_spans(data)

    for n in data:
        for f in fresh.spans:
            if int(n) >= f[0] and int(n) <= f[1]:
                result += 1

    return str(result)


def part2(data, test=False) -> str:
    result = 0
    fresh, data = get_fresh_spans(data)

    for f in fresh.spans:
        result += (f[1] - f[0]) + 1

    return str(result)
