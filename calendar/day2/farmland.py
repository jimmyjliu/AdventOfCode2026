def parse():
    path = "./calendar/day2/data.in"
    instructions = ""
    
    with open(path, 'r') as file:
        instructions = file.read()

    return instructions

def traverse(ins):
    # roygbv
    pattern = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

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

ins = parse()
# ins = 'roygbv'
print(traverse(ins))