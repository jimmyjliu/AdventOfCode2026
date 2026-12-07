from collections import defaultdict
import heapq

def main():
    path = './day1/data.in'
    ids = []
    with open(path, 'r') as file:
        for line in file:
            ids.append(int(line))

    freq = defaultdict(int)

    for id in ids:
        freq[id] += 1

    minh = []

    for id, frequency in freq.items():
        heapq.heappush(minh, (frequency, id))
        if len(minh) > 3:
            heapq.heappop(minh)

    res = 1
    for val in minh:
        res *= val[1]

    return res

print(main())