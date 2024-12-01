
def parse_input(data):
    list_one = []
    list_two = []
    for line in data:
        a = line.split("   ")
        list_one.append(a[0])
        list_two.append(a[1])
    return list_one, list_two


def part1(data, test=False) -> str:
    list_one, list_two = parse_input(data)
    list_one.sort()
    list_two.sort()
    result = 0
    for i in range(len(list_one)):
        result += abs(int(list_one[i]) - int(list_two[i]))
    return str(result)


def part2(data, test=False) -> str:
    list_one, list_two = parse_input(data)
    two_counts = {}
    for i in range(len(list_one)):
        if not list_two[i] in two_counts:
            two_counts[list_two[i]] = 0
        two_counts[list_two[i]] += 1

    result = 0
    for i in range(len(list_one)):
        if list_one[i] in two_counts:
            result += int(list_one[i]) * two_counts[list_one[i]]

    return str(result)
