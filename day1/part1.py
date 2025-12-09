import sys
from functools import reduce

lines = [line.strip() for line in sys.stdin]


def process(acc, line):
    cur, ans = acc

    direction = line[0]
    number = int(line[1:])

    if direction == "L":
        cur -= number
        cur = cur % 100
    else:
        cur += number
        cur = cur % 100
    if cur == 0:
        ans += 1

    return (cur, ans)


print(reduce(process, lines, (50, 0))[1])
