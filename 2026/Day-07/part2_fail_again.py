import re
from collections import defaultdict, deque

class K:
    BETWEEN = 0
    FROM = 1
    NEXT = 2

links = defaultdict(list)
queue = deque()
coords = {}

with open("tinyinput.txt", "r") as f:
    for line in f.readlines():
        if match := re.search(r"([A-Z]+) is at (\d+),(\d+)", line):
            node = match.group(1)
            x, y = match.group(2), match.group(3)
            coords[node] = (int(x), int(y))
        elif match := re.search(r"([A-Z]+) is ([+-]\d+),([+-]\d+) from ([A-Z]+)", line):
            node = match.group(1)
            x, y = match.group(2), match.group(3)
            parent = match.group(4)
            links[(node, node)].append((K.FROM, int(x), int(y), parent))
            links[(parent, parent)].append((K.FROM, -int(x), -int(y), node))
        elif match := re.search(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line):
            node = match.group(1)
            parent1, parent2 = match.group(2), match.group(3)

            links[(parent1, parent2)].append((K.BETWEEN, node))
            links[(parent1, node)].append((K.NEXT, parent2))
            links[(parent2, node)].append((K.NEXT, parent1))

for a in coords:
    for b in coords:
        queue.append((a, b))

marked = set()
def find():
    while queue:
        c1, c2 = queue.popleft()

        if (c1, c2) in marked:
            continue
        marked.add((c1, c2))

        x1, y1 = coords[c1]
        x2, y2 = coords[c2]

        for link in links[(c1, c2)]:
            match link:
                case (K.FROM, dx, dy, node):
                    coords[node] = x1 - dx, y1 - dy
                case (K.BETWEEN, node):
                    coords[node] = (x1 + x2) // 2, (y1 + y2) // 2
                case (K.NEXT, node):
                    coords[node] = 2 * x2 - x1, 2 * y2 - y1

            for key in coords.keys():
                queue.append((key, node))
                queue.append((node, key))

find()
print(coords.get("X"))