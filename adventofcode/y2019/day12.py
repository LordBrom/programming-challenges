import re

def parse_input(data):
    planets = []
    for line in data:
        reStr = "<x=([-0-9]+), y=([-0-9]+), z=([-0-9]+)>"
        reResult = re.search(reStr, line)
        planets.append({'pos': [
            int(reResult.group(1)),
            int(reResult.group(2)),
            int(reResult.group(3))
        ], 'vel': [0,0,0]})

    return planets

def take_step(planets):
    for p1i,p1 in enumerate(planets):
        for p2i,p2 in enumerate(planets):
            if p1i == p2i:
                continue

            for i in range(3):
                if p1['pos'][i] > p2['pos'][i]:
                    p1['vel'][i] -= 1
                elif p1['pos'][i] < p2['pos'][i]:
                    p1['vel'][i] += 1

    for p in planets:
        for i in range(3):
            p['pos'][i] += p['vel'][i]

    return planets

def system_energy(planets):
    result = 0

    for p in planets:
        result += sum(abs(x) for x in p['pos']) * sum(abs(x) for x in p['vel'])

    return result

def strify(planets):
    s = ""
    for p in planets:
        s += str(p['pos'] + p['vel'])
    return s


def part1(data, test=False) -> str:
    planets = parse_input(data)

    steps = 1000
    if test:
        steps = 100

    for _ in range(steps):
        planets = take_step(planets)

    return str(system_energy(planets))


def part2(data, test=False) -> str:
    planets = parse_input(data)
    found = set()
    steps = 0
    while True:
        s = strify(planets)
        print(s)
        if s in found:
            break
        found.add(s)
        #print(planets)
        input()
        planets = take_step(planets)
        steps += 1

    return str(steps)
