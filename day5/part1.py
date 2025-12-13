import sys


def helper(num):
    return 0


if __name__ == "__main__":
    count = 0
    lines = sys.stdin.read()
    [rules, ids] = lines.split("\n\n")
    rules = [(each.split("-")[0], each.split("-")[1]) for each in rules.splitlines()]
    ids = ids.splitlines()
    for id in ids:
        for min, max in rules:
            if int(id) >= int(min) and int(id) <= int(max):
                count += 1
                break
    print(count)
