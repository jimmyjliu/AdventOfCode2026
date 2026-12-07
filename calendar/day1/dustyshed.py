from collections import defaultdict
import heapq

def parse():
    path = './calendar/day1/data.in'
    ids = []
    with open(path, 'r') as file:
        for line in file:
            ids.append(int(line))

    return ids

def find_most_common(ids):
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

def find_least_common(ids):
    freq = defaultdict(int)
    
    for id in ids:
        freq[id] += 1

    maxh = []

    for id, frequency in freq.items():
        heapq.heappush(maxh, (-1 * frequency, id))
        if len(maxh) > 3:
            heapq.heappop(maxh)

    res = 1
    for val in maxh:
        res *= (val[1])

    return res

def main():
    ids = parse()

    print("contraptions, gizmos, and apparatuses: ", find_most_common(ids))
    print("contraptions, gizmos, and apparatuses: ", find_least_common(ids))

main()