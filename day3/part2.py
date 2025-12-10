import sys


def rating_v2(num: str) -> int:
    remaining = 12
    start_index = 0
    s = ""
    for i in range(remaining, 0, -1):
        char, new_index = get_biggest(num[start_index : len(num) - i + 1])
        start_index += new_index
        s = s + char

    return int(s)


def get_biggest(num: str) -> tuple[str, int]:
    ans = 0
    index = -1
    for i in range(len(num)):
        if int(num[i]) > ans:
            ans = int(num[i])
            index = i

    return str(ans), index + 1


if __name__ == "__main__":
    lines = [line.strip() for line in sys.stdin]
    print(sum([rating_v2(line) for line in lines]))
