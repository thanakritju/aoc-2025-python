import sys


def rating(num: str) -> int:
    ans = 0
    for i, c1 in enumerate(str(num)[: len(str(num))]):
        for c2 in str(num)[i + 1 :]:
            new = int(f"{c1}{c2}")
            if new > ans:
                ans = new

    return ans


if __name__ == "__main__":
    lines = [line.strip() for line in sys.stdin]
    print(sum([rating(line) for line in lines]))
