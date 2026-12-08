with open(path, 'r') as file:
        for line in file:
            ids.append(int(line))

    return ids