

def get_secret_num(num):
    step1 = num * 64
    num ^= step1
    num %= 16777216

    step2 = num // 32
    num ^= step2
    num %= 16777216

    step3 = num * 2048
    num ^= step3
    num %= 16777216

    return num


def part1(data, test=False) -> str:
    result = 0

    for num in data:
        secret = int(num)
        for _ in range(2000):
            secret = get_secret_num(secret)
        result += secret
    return str(result)


def part2(data, test=False) -> str:
    result = 0

    t_change = {}
    for num in data:
        sequence = []
        secret = int(num)
        found = []
        s = secret % 10
        for _ in range(2000):
            secret = get_secret_num(secret)
            diff = (secret % 10) - s
            s = secret % 10
            sequence.append(str(diff))
            seq_str = ",".join(sequence)
            if len(sequence) == 4:
                if not seq_str in found:
                    found.append(seq_str)
                    if not seq_str in t_change:
                        t_change[seq_str] = 0
                    t_change[seq_str] += secret % 10
                    sequence.pop(0)

    for cc in t_change:
        result = max(result, t_change[cc])

    return str(result)
