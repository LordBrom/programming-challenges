from aoc import Spans
from sys import maxsize

class Rule():
    def __init__(self, rule_data):
        sLine = rule_data.split(" ")
        self.has_check = False
        if len(sLine) > 5:
            self.has_check = True
            self.check_op = sLine[7]
            self.check_val = int(sLine[8])

        self.val_pos = 1
        self.op = sLine[3]
        if sLine[2] == "acc":
            self.val = int(sLine[4])
        else:
            self.val = int(sLine[2])
            self.val_pos = 2

    def run_check(self, acc):
        if not self.has_check:
            return True
        if self.check_op == ">":
            return acc > self.check_val
        else:
            return acc < self.check_val

    def run_rule(self, acc):
        if not self.run_check(acc):
            return acc

        if self.val_pos == 1:
            if self.op == "+":
                return acc + self.val
            else:
                return acc - self.val
        else:
            if self.op == "+":
                return self.val + acc
            else:
                return self.val - acc

    def reverse_rule(self, num):

        def do_calc(acc):
            if self.val_pos == 1:
                if self.op == "+":
                    return acc - self.val
                else:
                    return self.val - acc
            else:
                if self.op == "+":
                    return self.val - acc
                else:
                    return self.val - acc

        result = set()
        new_num = do_calc(num)

        if self.has_check and not self.run_check(new_num):
            result.add(num)
        elif self.has_check and self.run_check(num):
            result.add(new_num)
        else:
            if self.has_check:
                result.add(num)
            result.add(new_num)

        return result


def merge_ranges(ranges):
    merged = []
    for a,b in sorted(ranges):
        if merged and a < merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], b))
        else:
            merged.append((a,b))
    return merged

def run_rules(rules, acc):
    for rule in rules:
        acc = rule.run_rule(acc)
    return acc


def part1(data, test=False) -> str:
    rules = [Rule(r) for r in data]
    acc = 2026
    return str(run_rules(rules, acc))


def part2(data, test=False) -> str:
    rules = [Rule(r) for r in data]
    rules_reversed = rules[::-1]

    ranges = [(2026,2026)]
    for rule in rules_reversed:
        lo_c, hi_c = -maxsize, maxsize
        if rule.has_check:
            if rule.check_op == "<":
                hi_c = rule.check_val - 1
            else:
                lo_c = rule.check_val + 1
        found = []
        for a, b in ranges:
            pa, pb = (a - rule.val, b - rule.val) if rule.op == "+" else (rule.val - b, rule.val - a)
            if max(pa, lo_c) <= min(pb, hi_c):
                found.append((max(pa, lo_c), min(pb, hi_c)))
            if rule.has_check and rule.check_op == "<" and max(a, rule.check_val) <= b:
                found.append((max(a, rule.check_val), b))
            if rule.has_check and rule.check_op == ">" and a <= min(b, rule.check_val):
                found.append((a, min(b, rule.check_val)))
        ranges = merge_ranges(found)
    result = sum(b - a + 1 for a,b in ranges)
    print("result", result)
    input()


    spans = Spans()
    spans.add_value(2026)

    for i,rule in enumerate(rules_reversed):
        #print("b", spans)
        new_vals = set()
        for span in spans:
            new_vals = new_vals.union(rule.reverse_rule(span[0]))
            if span[0] != span[1]:
                new_vals = new_vals.union(rule.reverse_rule(span[1]))
        #print(sorted(new_vals))
        spans = Spans()
        for new_val in new_vals:
            spans.add_value(new_val)
        print(i, len(spans.spans), spans.get_span_count())
        #if i == 50:
        #    print(spans)
        #print("a", spans)
        #input()

    return str(spans.get_span_count())

    #157221471133328 - not right
    #157221471133329 - not right
    #47075779096662 - low



"""
470
1068
1041 - missing
1554 - has
1554
2383
2383
2384
2384
2384
2385
2026
"""
