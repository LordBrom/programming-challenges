
def is_safe(row):
    for i in range(len(row) - 1):
        if abs(row[i] - row[i + 1]) < 1 or abs(row[i] - row[i + 1]) > 3:
            return False

    row_sorted = row.copy()
    row_reversed = row.copy()

    row_sorted.sort()
    row_reversed.sort(reverse = True)

    if row != row_sorted and row != row_reversed:
        return False

    return True

def part1(data, test=False) -> str:
    result = 0

    for line in data:
        check = [int(x) for x in line.split()]
        if is_safe(check):
            result += 1

    return str(result)


def part2(data, test=False) -> str:
    result = 0

    for line in data:
        check = [int(x) for x in line.split()]
        if is_safe(check):
            result += 1
        else:
            for i in range(len(check)):
                new_check = check.copy()
                new_check.pop(i)
                if is_safe(new_check):
                    result += 1
                    break

    return str(result)
