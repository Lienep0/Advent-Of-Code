import re
from collections import defaultdict

class K:
    BETWEEN = 0
    FROM = 1
    AT = 2
    NEXT = 3

links = defaultdict(list)
with open("input.txt", "r") as f:
    for line in f.readlines():
        if match := re.search(r"([A-Z]+) is at (\d+),(\d+)", line):
            node = match.group(1)
            x, y = match.group(2), match.group(3)
            links[node].append((K.AT, int(x), int(y)))
        elif match := re.search(r"([A-Z]+) is ([+-]\d+),([+-]\d+) from ([A-Z]+)", line):
            node = match.group(1)
            x, y = match.group(2), match.group(3)
            parent = match.group(4)
            links[node].append((K.FROM, int(x), int(y), parent))
            links[parent].append((K.FROM, -int(x), -int(y), node))
        elif match := re.search(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line):
            node = match.group(1)
            parent1, parent2 = match.group(2), match.group(3)
            links[node].append((K.BETWEEN, parent1, parent2))
            links[parent1].append((K.NEXT, parent2, node))
            links[parent2].append((K.NEXT, parent1, node))

def print_marked(t):
    t = list(t)
    match t[1]:
        case K.AT:
            t[1] = "AT"
        case K.BETWEEN:
            t[1] = "BETWEEN"
        case K.FROM:
            t[1] = "FROM"
        case K.NEXT:
            t[1] = "NEXT"
    print(t)

marked = set()
coords_cache = {}
def rec_find_shovel(current):
    if current in coords_cache:
        print("hi")
        return True, coords_cache[current]
    
    queue = links[current].copy()
    found, coords = False, None

    while queue:
        currentpath = queue.pop()

        for_marked = (current, *currentpath)
        if for_marked in marked:
            continue
        print_marked(for_marked)
        marked.add(for_marked)

        match currentpath:
            case (K.BETWEEN, p1, p2):
                foundp1, p1coords = rec_find_shovel(p1)
                if not foundp1:
                    continue

                foundp2, p2coords = rec_find_shovel(p2)
                if not foundp2:
                    continue

                x1, y1 = p1coords
                x2, y2 = p2coords
                found, coords = True, ((x1 + x2) // 2, (y1 + y2) // 2)
                break

            case (K.FROM, dx, dy, p):
                foundp, pcoords = rec_find_shovel(p)
                if not foundp:
                    continue

                x, y = pcoords
                found, coords =True, (dx + x, dy + y)
                break
                
            case (K.AT, x, y):
                found, coords = True, (x, y)
                break
                
            case (K.NEXT, source, vector):
                found_s, s_coords = rec_find_shovel(source)
                if not found_s:
                    continue

                found_v, c_coords = rec_find_shovel(vector)
                if not found_v:
                    continue

                sx, sy = s_coords
                vx, vy = v_coords
                dx, dy = vx - sx, vy - sy
                found, coords = True, (vx + dx, vy + dy)
                break

    if found:
        coords_cache[current] = coords
    return found, coords

print(rec_find_shovel("X"))