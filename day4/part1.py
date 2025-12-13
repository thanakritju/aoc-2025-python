import sys


def helper(num):
    return 0


def count_roll(grids, i, j):
    count = 0
    for x, y in [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]:
        try:
            if i + x < 0 or j + y < 0:
                continue
            count += 1 if grids[i + x][j + y] == "@" else 0
        except:
            pass
    return count


if __name__ == "__main__":
    grids = [line.strip() for line in sys.stdin]
    ans = 0
    for i, line in enumerate(grids):
        for j, value in enumerate(line):
            if count_roll(grids, i, j) < 4 and value == "@":
                ans += 1
    print(ans)
