def count_nums(nums, reversed):
    ids = {}

    for num in nums:
        iNum = int(num)
        if not iNum in ids:
            ids[iNum] = 0
        ids[iNum] += 1

    sorted_ids = dict(sorted(ids.items(), key=lambda item: item[1], reverse=reversed))
    keys = list(sorted_ids.keys())
    return keys[0] * keys[1] * keys[2]

def part1(data, test=False) -> str:
    return str(count_nums(data, True))


def part2(data, test=False) -> str:
    return str(count_nums(data, False))
