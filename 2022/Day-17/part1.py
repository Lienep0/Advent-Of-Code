rocks = """
    ####

    .#.
    ###
    .#.

    ..#
    ..#
    ###

    #
    #
    #
    #

    ##
    ##
"""

class Rocks:
    def __init__(self, g):
        g = g.strip().replace(" ", "").split("\n")
        cells = [(i, j) for i in range(len(g)) for j in range(len(g[i])) if g[i][j] == "#"]

        ay, ax = cells[0]
        self.offsets = [(i - ay, j - ax) for i, j in cells[1:]]

    def __str__(self):
        ay, ax = 0, 0
        coordinates = [(ay, ax)]
        for dy, dx in self.offsets:
            coordinates.append((ay + dy, ax + dx))
        minx = min(c[1] for c in coordinates)
        miny = min(c[0] for c in coordinates)
        maxx = max(c[1] for c in coordinates)
        maxy = max(c[0] for c in coordinates)

        r = ""
        for i in range(miny, maxy + 1):
            for j in range(minx, maxx + 1):
                if (i, j) in coordinates:
                    r += "#"
                else:
                    r += "."
            r += "\n"
        return r[:-1]

rocks = [Rocks(r) for r in rocks.split("\n\n")]

with open("easyinput.txt", "r") as f:
    instructions = [c == ">" for c in f.read()]

def make_rock_fall(rock, base, i):
    # Placer le rocher
    # Souffler le vent 
    # Faire tomber de 1
    # Si c'est bon, return
    # Sinon, on recommence
    return base, i

total = 0
base = [0 for _ in range(7)]
for i in range(2022):
    base, instruction_pointer = make_rock_fall(rocks[i % len(rocks)], base, instruction_pointer)
    m = min(base)
    base = [b - m for b in base]
    total += m
print(total + max(base))