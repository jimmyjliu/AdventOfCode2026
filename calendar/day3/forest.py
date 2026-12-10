
def parse(string, is_path):
    if is_path:
        path = './calendar/day3/data.in'
        forest = []
        with open(path, 'r') as file:
            
            for line in file:
                row = []
                for char in line:
                    if char != '\n':
                        row.append(char)
                forest.append(row)
        return forest
    else:
        forest = []
        curr = []
        for char in string:
            if char == '\n':
                forest.append(curr.copy())
                curr.clear()
            else:
                curr.append(char)
        return forest


def is_square(forest, row1, col1, col2):
    side = col2 - col1

    if forest[row1 + side][col1] == "#" and forest[row1 + side][col2] == "#":
        return True
    return False

def count_squares(forest):
    n = len(forest)
    m = len(forest[0])

    squares = 0

    # for every position
    for i in range(n):
        for j in range(m):
            if forest[i][j] == "#":
                
                # for every remaining item in this row
                for col in range(j+1, m):
                    side = col - j
                    if forest[i][col] == "#" and (side + i) < n:
                        if is_square(forest,i,j,col):
                            squares += 1
    return squares

test = """#####
#####
#####
#####
#####
"""

arr = parse(test, True)
print("number of squares: ", count_squares(arr))