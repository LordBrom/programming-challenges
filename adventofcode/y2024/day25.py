


def part1(data, test=False) -> str:
    result = 0
    keys = []
    locks = []
    while len(data):
        new_obj = [0, 0, 0, 0, 0]
        line = data.pop(0)
        is_key = line[0] == "#"
        while line != "":
            for i,s in enumerate(line):
                if s == "#":
                    new_obj[i] += 1
            if len(data) > 0:
                line = data.pop(0)
            else:
                line = ""
        if is_key:
            keys.append([x - 1 for x in new_obj])
        else:
            locks.append([x - 1 for x in new_obj])

    for key in keys:
        for lock in locks:
            valid = True
            for i,_ in enumerate(key):
                if key[i] + lock[i] > 5:
                    valid = False
                    break
            if valid:
                result += 1

    return str(result)


def part2(data, test=False) -> str:
    return str("Merry Christmas!!!")
