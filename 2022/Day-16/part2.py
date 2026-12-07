import re
from itertools import product
from functools import cache
from tqdm import tqdm

links = {}
targets = []
flows = {}
with open("input.txt", "r") as f:
    for line in f.readlines():
        if match := re.search(r"Valve ([A-Z][A-Z]) has flow rate=(\d+); tunnels? leads? to valves? ((?:[A-Z][A-Z], )*[A-Z][A-Z])", line):
            node = match.group(1)
            flow = int(match.group(2))
            neighbors = match.group(3).split(", ")

            links[node] = neighbors
            if flow > 0:
                targets.append(node)
                flows[node] = flow
maxrate = sum(flows.values())

# Floyd-Warshall
nodes = links.keys()
distances = {(x, y): float("inf") for x, y in product(nodes, repeat=2)}
for node, neighbors in links.items():
    for neighbor in neighbors:
        distances[(node, neighbor)] = 1
        distances[(neighbor, node)] = 1
    distances[(node, node)] = 0
for k in nodes:
    for i in nodes:
        for j in nodes:
            if distances[(i, j)] > distances[(i, k)] + distances[(k, j)]:
                distances[(i, j)] = distances[(i, k)] + distances[(k, j)]

@cache
def find_best(targets):
    best = 0

    def find_rec_best(current, total, rate, time, already_visited):
        nonlocal best
        nonlocal targets

        # Si on est sur qu'on rattrappera jamais le mieux
        # Optimisable en prenant une meilleur heuristique
        if total + maxrate * time < best:
            return

        best = max(total + rate * time, best)

        # Si on a déjà tout ouvert, on s'en fiche
        if already_visited == pow(2, len(targets)) - 1:
            return

        # Si on a fini c'est bon
        if time == 0:
            return

        # Soit on est AA, soit on est déjà activé
        # Le seul choix à faire c'est qui activer ensuite
        for i, target in enumerate(targets):
            target_mask = 1 << (len(targets) - i - 1)
            if not (already_visited & target_mask):
                distance = distances[(current, target)]
                # Pas le temps d'y aller
                if time - distance <= 0:
                    continue

                new_open = already_visited | target_mask
                find_rec_best(target, total + rate * (distance + 1), rate + flows[target], time - distance - 1, new_open)

    find_rec_best("AA", 0, 0, 26, 0)
    return best

def partitions(l):
    for mask in product([False, True], repeat=len(l)):
        a = tuple(x for x, m in zip(l, mask) if m)
        b = tuple(x for x, m in zip(l, mask) if not m)
        yield a, b

totalbest = 0
for targets1, targets2 in tqdm(partitions(targets)):
    totalbest = max(totalbest, find_best(targets1) + find_best(targets2))
print(totalbest)

# I'm ashamed