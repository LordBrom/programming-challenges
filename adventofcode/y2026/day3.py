from aoc import Grid

def part1(data, test=False) -> str:
    result = 0
    trees = []

    grid = Grid(data)
    for r,row in enumerate(data):
        for c,point in enumerate(row):
            if point == "#":
                trees.append([r,c])

    for tree in trees:
        for i in range(tree[1] + 1, grid.width):
            if grid.get_pos(tree[0], i):
                p2 = i - tree[1]

                if grid.get_pos(tree[0] + p2, i) and grid.get_pos(tree[0] + p2, tree[1]):
                    result += 1

    return str(result)


def part2(data, test=False) -> str:
    trees = []

    result = 0

    grid = Grid(data)
    for r,row in enumerate(data):
        for c,point in enumerate(row):
            if point == "#":
                trees.append([r,c])

    for tree in trees:
        for check in trees:
            if tree == check:
                continue
            if tree[0] > check[0] or tree[1] >= check[1]:
                continue

            d1 = check[0] - tree[0]
            d2 = check[1] - tree[1]

            br = [check[0] + d2, check[1] - d1]
            bl = [tree[0] + d2, tree[1] - d1]

            if grid.get_pos(br[0],br[1]) and grid.get_pos(bl[0], bl[1]):
                result += 1

    return str(result)
