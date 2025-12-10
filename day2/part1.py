import sys


def get_invalid(num1, num2):
    s = 0
    for i in range(num1, num2 + 1):
        if is_invalid(i):
            s += i

    return s


def is_invalid(num):
    s = str(num)
    mid = len(s) // 2
    if len(s) % 2 != 0:
        return False
    left = s[:mid]
    right = s[mid:]
    return left == right


if __name__ == "__main__":
    lines = [line.strip() for line in sys.stdin]
    input = lines[0]
    ans = 0
    for each in input.split(","):
        [num1, num2] = each.split("-")
        ans += get_invalid(int(num1), int(num2))

    print(ans)
