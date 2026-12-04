import math

def compare_segments(seg1, seg2):
    for i in range(len(seg1)):
        if seg1[i] == '?' and seg2[i] != '?':
            seg1 = seg1[:i] + seg2[i] + seg1[i + 1:]
            continue
        if seg1[i] == '?' or seg2[i] == '?':
            continue
        if seg1[i] != seg2[i]:
            return False, seg1
    return True, seg1


def find_shortest_segment(barcode):
    if barcode.count("?") == len(barcode):
        return 1
    if barcode.count("?") == len(barcode) - 1:
        return 1
    for i in range(1, len(barcode) + 1):
        code = barcode[:i]
        good = True
        for j in range(1, math.ceil(len(barcode) / len(code)) + 1):
            check_pos = len(code) * j
            check = barcode[check_pos:check_pos + len(code)].ljust(len(code), "?")
            c, code = compare_segments(code, check)
            if not c:
                good = False
                break

        if good:
            return len(code)
    return len(barcode)


def part1(data, test=False) -> str:
    result = 0

    for barcode in data:
        result += find_shortest_segment(barcode)

    return str(result)


def part2(data, test=False) -> str:
    barcode = "".join(data)
    result = find_shortest_segment(barcode)
    return str(result)
