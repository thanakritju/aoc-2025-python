import sys
import heapq


def util(num, num2):
    return 0


def merge(arr, item):
    index_to_insert = -1
    for i, (min, max) in enumerate(arr):
        if item[0] > max:
            index_to_insert = i + 1
        else:
            if item[0] > min:
                
    return arr[:index_to_insert] + [item] + arr[index_to_insert:]


if __name__ == "__main__":
    count = 0
    pq = []
    lines = sys.stdin.read()
    [rules, _] = lines.split("\n\n")
    rules = [(each.split("-")[0], each.split("-")[1]) for each in rules.splitlines()]
    for min, max in rules:
        heapq.heappush(pq, (int(min), False))
        heapq.heappush(pq, (int(max), True))

    min = 0

    while pq:
        value, isMax = heapq.heappop(pq)
        print(value, isMax)
        if isMax:
            count += value - min + 1
            min = 0
        else:
            if min == 0:
                min = value
    print(count)
