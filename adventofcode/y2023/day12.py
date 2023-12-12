from functools import lru_cache

@lru_cache
def count_arrangements(lava_row, key):
    if len(lava_row) == 0:
        if len(key) == 0:
            return 1
        return 0

    if lava_row[0] == ".":
        return count_arrangements(lava_row[1:], key)

    elif lava_row[0] == "?":

        string_list_fixed = list(lava_row)
        string_list_broken = list(lava_row)
        string_list_fixed[0] = "."
        string_list_broken[0] = "#"

        lava_row_fixed = "".join(string_list_fixed)
        lava_row_broken = "".join(string_list_broken)

        return count_arrangements(lava_row_fixed, key) + count_arrangements(lava_row_broken, key)

    else:
        if len(key) == 0:
            return 0

        elif len(lava_row) < key[0]:
            return 0

        elif lava_row[0:key[0]].find(".") != -1:
            return 0

        elif len(key) > 1:
            if len(lava_row) < key[0] + 1 or lava_row[key[0]] == "#":
                return 0

            return count_arrangements(lava_row[key[0] + 1:], key[1:])
        else:
            return count_arrangements(lava_row[key[0]:], key[1:])

    return 0

def split_input(line, multiplier = 1):
    line_split = line.split(" ")
    key = [int(x) for x in line_split[1].split(",")]
    return ((line_split[0] + "?") * multiplier)[:-1], tuple(key * multiplier)

def part1(data, test=False) -> str:
    result = 0
    for row in data:
        lava_row, key = split_input(row)
        result += count_arrangements(lava_row, key)
    return str(result)


def part2(data, test=False) -> str:
    result = 0
    for row in data:
        lava_row, key = split_input(row, 5)
        result += count_arrangements(lava_row, key)
    return str(result)

