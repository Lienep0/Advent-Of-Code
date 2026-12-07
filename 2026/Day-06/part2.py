from collections import defaultdict, deque
from time import time

start = time()
links = defaultdict(set)
with open("input.txt", "r") as f:
    for line in f.readlines():
        node, neighbors = line.split("-")
        node = int(node)
        neighbors = list(map(int, neighbors.split(",")))
        links[node] |= set(neighbors)
        for neighbor in neighbors:
            links[neighbor].add(node)
totalsize = max(links.keys())

def distance(s, t):
    seen = set()
    q = deque([(s, 0)])
    while q:
        c, d = q.popleft()
        if c == t:
            return d
        for n in links[c]:
            if n in seen:
                continue
            seen.add(n)
            q.append((n, d+1))

def trouver_target(pts, ds):
    (x0, y0), d0 = pts[0], ds[0]
    (x1, y1), d1 = pts[1], ds[1]
    (x2, y2), d2 = pts[2], ds[2]
    for x in range(x0 - d0, x0 + d0 + 1):
        r = d0 - abs(x - x0)
        for y in {y0 - r, y0 + r}:
            if (abs(x - x1) + abs(y - y1) == d1 and abs(x - x2) + abs(y - y2) == d2):
                return x, y

target = 2026
starts = [1, 2, 3]
startcoordinates = [(47, 30), (29, 59), (56, 35)]
distances = [distance(s, target) for s in starts]

min_distance_index = distances.index(min(distances))
startcoordinates = [startcoordinates[min_distance_index]] + startcoordinates[:min_distance_index] + startcoordinates[min_distance_index + 1:]
starts = [starts[min_distance_index]] + starts[:min_distance_index] + starts[min_distance_index + 1:]
distances = [distances[min_distance_index]] + distances[:min_distance_index] + distances[min_distance_index + 1:]

print(trouver_target(startcoordinates, distances))