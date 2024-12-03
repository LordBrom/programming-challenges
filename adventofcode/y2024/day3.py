
import re

RE_STR = "mul\(([0-9]{1,3}),([0-9]{1,3})\)"

def part1(data, test=False) -> str:
    result = 0
    for line in data:
        for (a, b) in re.findall(RE_STR, line):
            result += int(a) * int(b)

    return str(result)


def part2(data, test=False) -> str:
    result = 0
    mul_on = True
    for line in data:
        for a in re.finditer(RE_STR, line):
            try:
                do_pos = (line[0:a.start()]).rindex('do()')
            except:
                do_pos = -1
            try:
                dont_pos = (line[0:a.start()]).rindex("don't()")
            except:
                dont_pos = -2

            if do_pos != -1 or dont_pos != -2:
                mul_on = do_pos >= dont_pos

            if mul_on:
                result += int(a.group(1)) * int(a.group(2))

    return str(result)
