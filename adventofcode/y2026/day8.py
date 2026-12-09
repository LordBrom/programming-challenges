
from math import sqrt, floor

def part1(data, test=False) -> str:
    seed = data[0].split(" ")[1]
    start = int(data[1].split(" ")[2])
    length = int(data[2].split(" ")[2])

    password = seed
    step = 0
    while len(password) < start + length:
        password += password[step:step + step + 1][::-1]
        step += 1

    return str(password[start - 1: (start + length) - 1])


def part2(data, test=False) -> str:
    seed = data[0].split(" ")[1]
    start = int(data[1].split(" ")[2])
    length = int(data[2].split(" ")[2])
    start += 100000000000000

    second_seed = seed
    step = 0
    while step < 10:
        second_seed += second_seed[step:step + step + 1][::-1]
        step += 1

    password = ""
    for i in range(length):
        target = (start + i) - 1

        while target > len(second_seed):
            source = floor((sqrt((target * 8) + 1) - 1) // 2)

            s_target = floor((source * (source + 1)) // 2)
            target_offset = target - s_target

            target = source + (source - target_offset)

        password += second_seed[target]

    return password
