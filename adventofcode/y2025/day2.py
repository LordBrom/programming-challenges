
def check_id(id):
    s_id = str(id)
    if s_id[:len(s_id) // 2] == s_id[(len(s_id) // 2):]:
        return True
    return False

def check_id_part2(id):
    s_id = str(id)
    for i in range(1, (len(s_id) // 2) + 1):
        check = True
        if len(s_id) // i != len(s_id) / i:
            continue
        for n in range(1,  len(s_id) // i):
            if s_id[:i] != s_id[i*n:(i*(n +1))]:
                check = False
                break
        if check:
            return True
    return False

def part1(data, test=False) -> str:
    result = 0
    for r in data[0].split(","):
        mid = r.index("-")
        start = r[:mid]
        end = r[mid+1:]
        for i in range(int(start), int(end) + 1):
            if (check_id(i)):
                result += i
    return str(result)


def part2(data, test=False) -> str:
    check_id_part2(123123)
    result = 0
    for r in data[0].split(","):
        mid = r.index("-")
        start = r[:mid]
        end = r[mid+1:]
        for i in range(int(start), int(end) + 1):
            if (check_id_part2(i)):
                result += i
    return str(result)
