
from aoc import Directions as D

class Box():
    def __init__(self, r, c) -> None:
        self.left = [r, c]
        self.right = [r, c + 1]

    def __eq__(self, value: object) -> bool:
        if not isinstance(value, list):
            return False
        if len(value) != 2:
            return False
        return value == self.left or value == self.right

    def __str__(self) -> str:
        return str(self.left) + " " + str(self.right)

    def move(self, dir):
        self.left = list(D.next_step(dir, self.left))
        self.right = list(D.next_step(dir, self.right))


def parse_input(data, part2=False):
    grid = []
    bot = []
    boxes = []
    path = ""

    s = 0
    for i in range(len(data)):
        if data[i] == "":
            s = i

    for r in range(s):
        new_row = []
        for c in range(len(data[r])):
            if data[r][c] == "#":
                new_row.append(False)
                if part2:
                    new_row.append(False)

            else:
                new_row.append(True)
                if part2:
                    new_row.append(True)

                if data[r][c] == "@":
                    if part2:
                        bot = [r, c * 2]
                    else:
                        bot = [r, c]

                elif data[r][c] == "O":
                    if part2:
                        boxes.append(Box(r, c * 2))
                    else:
                        boxes.append([r, c])

        grid.append(new_row)
    for i in range(s + 1, len(data)):
        path += data[i]

    return grid, bot, boxes, path


def move_boxes(grid, bot, boxes, path, part2=False):

    for d in path:
        dir = D.get_direction(d)
        move_to = D.next_step(dir, bot)
        can_move = True

        boxes_to_move = set()
        checked = set()

        to_check = set()
        to_check.add(move_to)
        while len(to_check):
            c = to_check.pop()
            checked.add(c)
            c = list(c)

            if not grid[c[0]][c[1]]:
                can_move = False
                break

            if c in boxes:
                box_i = boxes.index(c)
                boxes_to_move.add(box_i)

                if not part2:
                    n_box = D.next_step(dir, boxes[box_i])
                    if not n_box in checked:
                        to_check.add(n_box)
                else:
                    n_left = D.next_step(dir, boxes[box_i].left)
                    if not n_left in checked:
                        to_check.add(n_left)

                    n_right = D.next_step(dir, boxes[box_i].right)
                    if not n_right in checked:
                        to_check.add(n_right)

        if can_move:
            bot = D.next_step(dir, bot)
            for i in boxes_to_move:
                if not part2:
                    boxes[i] = list(D.next_step(dir, boxes[i]))
                else:
                    boxes[i].move(dir)

    return boxes


def part1(data, test=False) -> str:
    result = 0
    grid, bot, boxes, path = parse_input(data)
    boxes = move_boxes(grid, bot, boxes, path)

    for box in boxes:
        result += 100 * box[0] + box[1]

    return str(result)


def part2(data, test=False) -> str:
    result = 0
    grid, bot, boxes, path = parse_input(data, True)
    boxes = move_boxes(grid, bot, boxes, path, True)

    for box in boxes:
        result += 100 * box.left[0] + box.left[1]

    return str(result)
