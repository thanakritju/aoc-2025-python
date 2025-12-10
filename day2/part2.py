import sys


def get_repeated_at_least_twice(num1, num2):
    s = 0
    for i in range(num1, num2 + 1):
        if repeated_at_least_twice(i):
            s += i

    return s


def repeated_at_least_twice(num):
    s = str(num)
    mid = len(s) // 2
    for d in range(mid):
        if len(s) % (d + 1) != 0:
            continue
        n = s[0 : d + 1]
        if all([x == "" for x in s.split(n)]):
            return True
    return False


if __name__ == "__main__":
    lines = [line.strip() for line in sys.stdin]
    input = lines[0]
    ans = 0
    for each in input.split(","):
        [num1, num2] = each.split("-")
        ans += get_repeated_at_least_twice(int(num1), int(num2))

    print(ans)
