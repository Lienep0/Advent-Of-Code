import re

class K:
    BETWEEN = 0
    FROM = 1
    AT = 2

links = {}
with open("input.txt", "r") as f:
    for line in f.readlines():
        if match := re.search(r"([A-Z]+) is at (\d+),(\d+)", line):
            node = match.group(1)
            x, y = match.group(2), match.group(3)
            links[node] = (K.AT, int(x), int(y))
        elif match := re.search(r"([A-Z]+) is ([+-]\d+),([+-]\d+) from ([A-Z]+)", line):
            node = match.group(1)
            x, y = match.group(2), match.group(3)
            parent = match.group(4)
            links[node] = (K.FROM, int(x), int(y), parent)
        elif match := re.search(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line):
            node = match.group(1)
            parent1, parent2 = match.group(2), match.group(3)
            links[node] = (K.BETWEEN, parent1, parent2)

def rec_find_shovel(current):
    match links[current]:
        case (K.BETWEEN, p1, p2):
            x1, y1 = rec_find_shovel(p1)
            x2, y2 = rec_find_shovel(p2)
            return (x1 + x2) // 2, (y1 + y2) // 2
        case (K.FROM, dx, dy, p):
            x, y = rec_find_shovel(p)
            return dx + x, dy + y
        case (K.AT, x, y):
            return x, y

finalx, finaly = rec_find_shovel("SHOVEL")
print(f"{finalx},{finaly}")