
import re

def run_hash(word):
    result = 0
    for l in word:
        result += ord(l)
        result *= 17
        result %= 256

    return result

def part1(data, test=False) -> str:
    steps = data[0].split(",")
    result = 0
    for step in steps:
        result += run_hash(step)

    return str(result)


def part2(data, test=False) -> str:
    steps = data[0].split(",")
    hash_map = {}
    re_str = "([a-zA-Z]+)(=|-)([0-9]*)"

    for step in steps:
        re_result = re.search(re_str, step)
        box = run_hash(re_result.group(1))

        if re_result.group(2) == "=":
            if not box in hash_map:
                hash_map[box] = []
            found = False
            for i,n in enumerate(hash_map[box]):
                if n[0] == re_result.group(1):
                    hash_map[box][i] = (re_result.group(1), re_result.group(3))
                    found = True

            if not found:
                hash_map[box].append((re_result.group(1), re_result.group(3)))

        else:
            if not box in hash_map:
                continue
            for i,n in enumerate(hash_map[box]):
                if n[0] == re_result.group(1):
                    hash_map[box].pop(i)

    result = 0

    for box in hash_map:
        for i,focus in enumerate(hash_map[box]):
            result += (int(box) + 1) * (i + 1) * int(focus[1])

    return str(result)
