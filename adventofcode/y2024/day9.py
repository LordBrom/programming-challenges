
def part1(data, test=False) -> str:
    result = 0
    blocks = [int(x) for i,x in enumerate(data[0]) if i % 2 == 0]
    spaces = [int(x) for i,x in enumerate(data[0]) if i % 2 == 1]
    pos = 0
    block_id = -1
    while block_id < len(blocks) - 1:
        block_id += 1

        for _ in range(blocks[block_id]):
            result += block_id * pos
            pos += 1

        if len(spaces) > 0:
            next_space = spaces.pop(0)
            for _ in range(next_space):
                end_block_id = len(blocks) - 1
                if end_block_id <= block_id:
                    break
                blocks[-1] -= 1
                if blocks[-1] == 0:
                    blocks.pop()
                result += end_block_id * pos
                pos += 1
    return str(result)


def part2(data, test=False) -> str:
    result = 0
    blocks = [int(x) for i,x in enumerate(data[0]) if i % 2 == 0]
    spaces = [int(x) for i,x in enumerate(data[0]) if i % 2 == 1]
    filled_spaces = [0 for _ in spaces]
    moved_blocks = []
    for block_id,end_block_size in reversed(list(enumerate(blocks))):
        for s_i, space_size in enumerate(spaces):
            if s_i >= block_id:
                break
            if space_size - filled_spaces[s_i] >= end_block_size:
                pos = sum(blocks[:s_i + 1]) + sum(spaces[:s_i])
                pos += filled_spaces[s_i]
                for _ in range(end_block_size):
                    result += pos * block_id
                    pos += 1
                filled_spaces[s_i] += end_block_size
                moved_blocks.append(block_id)
                break
    pos = 0
    for block_id, block_size in enumerate(blocks):
        if block_id in moved_blocks:
            pos += blocks[block_id]
        else:
            for _ in range(block_size):
                result += pos * block_id
                pos += 1
        if block_id < len(spaces):
            pos += spaces[block_id]

    return str(result)
