from collections import defaultdict

def parse():
    path = "./calendar/day2/data.in"
    instructions = ""
    
    with open(path, 'r') as file:
        instructions = file.read()

    return instructions

# roygbv
pattern = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

def traverse(ins):
    distance = 0
    ptr = 0

    for char in ins:
        ltr_idx = pattern[char]
        if ptr == ltr_idx:
            distance += 6
        elif ptr < ltr_idx:
            distance += ltr_idx - ptr
            ptr = ltr_idx
        else:
            distance += 6 - ptr + ltr_idx
            ptr = ltr_idx

    return distance

def distance(x, y):
    if x == y:
        return 6
    elif x < y :
        return y - x
    else:
        return 6 - x + y

# rearrange instruction to a string that allows for furthest travel distance
def rearrange(ins):
    freq = defaultdict(int)

    res = []
    for char in ins:
        freq[char] += 1

    ptr = 0
    while len(freq) > 0:
        best_dist = 0
        best_char = ""

        for char in freq.keys():
            curr_dis = distance(ptr, pattern[char])
            if curr_dis > best_dist:
                best_dist = curr_dis
                best_char = char
        
        ptr = pattern[best_char]
        res.extend([best_char] * freq[best_char])

        del freq[best_char]

    return "".join(res)

ins = parse()
# ins = 'roygbv'
print("distance traveled: ", traverse(ins))
print("furthest distance possible: ", traverse(rearrange(ins)))