import re
from collections import deque

links = {}
targets = []
flows = []
with open("easyinput.txt", "r") as f:
    for line in f.readlines():
        if match := re.search(r"Valve ([A-Z][A-Z]) has flow rate=(\d+); tunnels? leads? to valves? ((?:[A-Z][A-Z], )*[A-Z][A-Z])", line):
            node = match.group(1)
            flow = int(match.group(2))
            leads = match.group(3).split(", ")

            links[node] = leads
            if flow > 0:
                targets.append(node)
                flows.append(flow)

maxrate = sum(flows)
start = "AA"
nsteps = 30

best = 0 # Calculated with current_total + minutes_left * current_rate
seen = set()
# Current node, total, rate, minutes left and set of open valves
queue = deque([(start, 0, 0, nsteps, 0)])
while queue:
    current_state = queue.pop()
    if current_state in seen:
        continue
    seen.add(current_state)
    # print(current_state)

    current, total, rate, minutes_left, already_open = current_state
    expected = total + rate * minutes_left

    # Si on est sur qu'on rattrappera jamais le mieux
    # Optimisable en prenant le vrai max rate
    if total + maxrate * minutes_left < best:
        continue

    best = max(expected, best)

    # Si on a déjà tout ouvert, on s'en fiche
    if already_open == pow(2, len(targets)) - 1:
        continue

    # Si on a fini c'est bon
    if minutes_left == 0:
        continue

    if current in targets:
        current_index = targets.index(current)
        current_mask = 1 << (len(targets) - current_index - 1)
        if not (already_open & current_mask):
            new_open = already_open | current_mask
            queue.appendleft((current, total + rate, rate + flows[current_index], minutes_left - 1, new_open))

    for neighbor in links[current]:
        queue.appendleft((neighbor, total + rate, rate, minutes_left - 1, already_open))

print(best)