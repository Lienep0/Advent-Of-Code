import re
import z3

solver = z3.Solver()

with open("input.txt", "r") as f:
    for line in f.readlines():
        if match := re.search(r"([A-Z]+) is at (\d+),(\d+)", line):
            node = match.group(1)
            x, y = int(match.group(2)), int(match.group(3))

            nx, ny = z3.Reals(f"{node}_x {node}_y")
            solver.add(nx == x, ny == y)

        elif match := re.search(r"([A-Z]+) is ([+-]\d+),([+-]\d+) from ([A-Z]+)", line):
            node = match.group(1)
            x, y = int(match.group(2)), int(match.group(3))
            parent = match.group(4)

            nx, ny = z3.Reals(f"{node}_x {node}_y")
            px, py = z3.Reals(f"{parent}_x {parent}_y")
            solver.add(nx == x + px, ny == y + py)

        elif match := re.search(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line):
            node = match.group(1)
            parent1, parent2 = match.group(2), match.group(3)

            nx, ny = z3.Reals(f"{node}_x {node}_y")
            p1x, p1y = z3.Reals(f"{parent1}_x {parent1}_y")
            p2x, p2y = z3.Reals(f"{parent2}_x {parent2}_y")
            solver.add(nx == ((p1x + p2x) / 2), ny == ((p1y + p2y) / 2))

target = "X"

result = solver.check()
if result == z3.sat:
    m = solver.model()
    tx, ty = z3.Reals(f"{target}_x {target}_y")
    print(f"{m[tx]},{m[ty]}")