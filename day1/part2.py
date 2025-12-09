import sys
import math
from functools import reduce

lines = [line.strip() for line in sys.stdin]

cur = 50
new = 50
ans = 0

for line in lines:
    direction = line[0]
    number = int(line[1:])
    if direction == "L":
        new = cur - number
    else:
        new = cur + number
    add = 0
    if new == 0:
        add = 1
    else:
        add = abs(new // 100)
        if new < 0:
            if cur == 0:
                add -= 1
            if new != 0 and new % 100 == 0:
                add += 1
    cur = new % 100
    ans += add

print(ans)
