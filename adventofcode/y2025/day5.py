
class Spans():
    def __init__(self):
        self.spans = []

    def add_span(self, span_start, span_end):
        added = False
        for i,f in enumerate(self.spans):
            if span_start <= f[0] and span_end >= f[0] and span_end <= f[1]:
                added = True
                self.spans[i][0] = span_start
            elif span_start >= f[0] and span_start <= f[1] and span_end >= f[1]:
                added = True
                self.spans[i][1] = span_end
            elif span_start <= f[0] and span_end >= f[1]:
                added = True
                self.spans[i][0] = span_start
                self.spans[i][1] = span_end
            elif span_start >= f[0] and span_end <= f[1]:
                added = True
        if not added:
            self.spans.append([span_start, span_end])
        changed = False
        new_span = list(self.spans)
        while not changed:
            changed = True
            for i,f in enumerate(self.spans):
                for j,c in enumerate(self.spans):
                    if c[0] == -1:
                        continue
                    if i == j:
                        continue

                    if c[0] < f[0] and c[1] > f[0] and c[1] <= f[1]:
                        changed = False
                        new_span[i][0] = c[0]
                        new_span[j][0] = -1
                        new_span[j][1] = -1
                        self.spans[j][0] = -1
                        self.spans[j][1] = -1
                    elif c[0] > f[0] and c[0] < f[1] and c[1] >= f[1]:
                        changed = False
                        new_span[i][1] = c[1]
                        new_span[j][0] = -1
                        new_span[j][1] = -1
                        self.spans[j][0] = -1
                        self.spans[j][1] = -1
                    elif c[0] <= f[0] and c[1] >= f[1]:
                        changed = False
                        new_span[i][0] = c[0]
                        new_span[i][1] = c[1]
                        new_span[j][0] = -1
                        new_span[j][1] = -1
                        self.spans[j][0] = -1
                        self.spans[j][1] = -1

        for i,s in enumerate(new_span):
            if s[0] == -1:
                new_span.pop(i)

        self.spans = new_span



def part1(data, test=False) -> str:
    result = 0
    fresh = Spans()
    line = data.pop(0)
    while line != "":
        splitLine = line.split("-")
        start = int(splitLine[0])
        end = int(splitLine[1])
        fresh.add_span(start, end)
        line = data.pop(0)

    for n in data:
        for f in fresh.spans:
            if int(n) >= f[0] and int(n) <= f[1]:
                result += 1
                break


    return str(result)


def part2(data, test=False) -> str:
    result = 0
    fresh = Spans()
    line = data.pop(0)
    while line != "":
        splitLine = line.split("-")
        start = int(splitLine[0])
        end = int(splitLine[1])
        fresh.add_span(start, end)
        line = data.pop(0)

    for f in fresh.spans:
        if f[0] == -1:
            continue
        result += (f[1] - f[0]) + 1

    return str((result))
