
def do_operation(target, nums, count = 0, i = 0):
    if i == len(nums):
        return count == target

    if i == 0:
        count = 0
    if do_operation(target, nums, count + nums[i], i + 1):
        return True
    if i == 0:
        count = 1
    if do_operation(target, nums, count * nums[i], i + 1):
        return True

    return False

def do_operation_with_or(target, nums, count = 0, i = 0):
    if i == len(nums):
        return count == target

    if i == 0:
        count = 0
    if do_operation_with_or(target, nums, count + nums[i], i + 1):
        return True

    if do_operation_with_or(target, nums, int(str(count) + str(nums[i])), i + 1):
        return True

    if i == 0:
        count = 1
    if do_operation_with_or(target, nums, count * nums[i], i + 1):
        return True

    return False


def part1(data, test=False) -> str:
    result = 0

    for line in data:
        target, rest = line.split(": ")
        nums = [int(x) for x in rest.split(" ")]
        if do_operation(int(target), nums):
            result += int(target)

    return str(result)


def part2(data, test=False) -> str:
    result = 0

    for line in data:
        target, rest = line.split(": ")
        nums = [int(x) for x in rest.split(" ")]
        if do_operation_with_or(int(target), nums):
            result += int(target)

    return str(result)
