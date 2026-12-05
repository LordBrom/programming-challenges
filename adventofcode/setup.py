import sys
from datetime import datetime, timedelta


def main(args=None):
    now = datetime.now() + timedelta(days=1)
    thisYear = now.year
    thisDay = now.day
    year = input(f"Year ({thisYear}): ") or str(thisYear)
    day = input(f"Day ({thisDay}): ") or str(thisDay)

    default = '\n\
def part1(data, test=False) -> str:\n\
    result = 0\n\
    return str(result)\n\
\n\
\n\
def part2(data, test=False) -> str:\n\
    result = 0\n\
    return str(result)\n\
'
    mainPath = "y" + year + "/day" + day + ".py"
    inputPath = "y" + year + "/inputs/day" + day + ".in"
    testPath = "y" + year + "/testInputs/day" + day + ".in"

    main = open(mainPath, "x")
    main.write(default)
    open(inputPath, "x")
    open(testPath, "x")


if __name__ == "__main__":
    main(sys.argv[1:])
