
import re

class Workflow():
    def __init__(self, in_data) -> None:
        data_split = in_data.split("{")
        self.name = data_split[0]
        self.rules = []
        self.final_rule = None

        re_str = "([a-z])(<|>)([0-9]+):([a-zA-Z]+)"
        for parse_rule in data_split[1][:-1].split(","):
            re_result = re.search(re_str, parse_rule)
            if re_result != None:
                self.rules.append([re_result.group(1), re_result.group(2), int(re_result.group(3)), re_result.group(4)])
            else:
                self.rules.append([parse_rule])


    def run_rule(self, rating, workflows):
        for rule in self.rules:
            if len(rule) == 1:
                if rule[0] == "A":
                    return True
                elif rule[0] == "R":
                    return False
                else:
                    return workflows[rule[0]].run_rule(rating, workflows)

            elif rule[1] == ">":
                if rating[rule[0]] > rule[2]:
                    if rule[3] == "A":
                        return True
                    elif rule[3] == "R":
                        return False
                    else:
                        return workflows[rule[3]].run_rule(rating, workflows)

            else:
                if rating[rule[0]] < rule[2]:
                    if rule[3] == "A":
                        return True
                    elif rule[3] == "R":
                        return False
                    else:
                        return workflows[rule[3]].run_rule(rating, workflows)


def get_ratings(flow_name, workflows, ratings, index):
    if flow_name == "A":
        return  (ratings['x'][1] - ratings['x'][0] + 1) * \
                (ratings['m'][1] - ratings['m'][0] + 1) * \
                (ratings['a'][1] - ratings['a'][0] + 1) * \
                (ratings['s'][1] - ratings['s'][0] + 1)

    elif flow_name == "R":
        return 0

    flow = workflows[flow_name]

    if len(flow.rules[index]) > 1:
        letter = flow.rules[index][0]
        num = flow.rules[index][2]
        next = flow.rules[index][3]
        angle = flow.rules[index][1]

        if angle == ">":

            ratings_copy = ratings.copy()

            ratings_copy[letter] = (ratings[letter][0], num)
            a = get_ratings(flow_name, workflows, ratings_copy, index + 1)

            ratings_copy[letter] = (num + 1, ratings[letter][1])
            b = get_ratings(next, workflows, ratings_copy, 0)

            return a + b

        elif angle == "<":

            ratings_copy = ratings.copy()

            ratings_copy[letter] = (ratings[letter][0], num - 1)
            a = get_ratings(next, workflows, ratings_copy, 0)

            ratings_copy[letter] = (num, ratings[letter][1])
            b = get_ratings(flow_name, workflows, ratings_copy, index + 1)

            return a + b

    return get_ratings(flow.rules[index][0], workflows, ratings, 0)


def parse_workflows(data):
    workflows = {}

    while data[0] != "":
        new_workflow = Workflow(data.pop(0))
        workflows[new_workflow.name] = new_workflow
    data.pop(0)

    re_str = "{x=([0-9]+),m=([0-9]+),a=([0-9]+),s=([0-9]+)}"
    ratings = []
    for line in data:
        re_result = re.search(re_str, line)
        ratings.append({
            'x': int(re_result.group(1)),
            'm': int(re_result.group(2)),
            'a': int(re_result.group(3)),
            's': int(re_result.group(4))
        })

    return workflows, ratings

def part1(data, test=False) -> str:
    workflows, ratings = parse_workflows(data)

    result = 0
    for rating in ratings:
        if workflows['in'].run_rule(rating, workflows):
            result += rating['x'] + rating['m'] + rating['a'] + rating['s']

    return str(result)

def part2(data, test=False) -> str:
    workflows, _ = parse_workflows(data)

    check = {
        "x": (1, 4000),
        "m": (1, 4000),
        "a": (1, 4000),
        "s": (1, 4000)
    }

    return str(get_ratings('in', workflows, check, 0))
