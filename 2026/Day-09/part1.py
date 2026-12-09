# UP, RIGHT, DOWN, LEFT
DIRS = [(-1, 0), (0, 1), (1, 0), (0, -1)]
CONNECTIONS = ["|7F", "-7J", "|LJ", "-LF"]

class SetDirections:
    UPRIGHT = set(((-1, 0), (0, 1)))
    UPDOWN = set(((-1, 0), (1, 0)))
    UPLEFT = set(((-1, 0), (0, -1)))
    RIGHTDOWN = set(((0, 1), (1, 0)))
    RIGHTLEFT = set(((0, 1), (0, -1)))
    DOWNLEFT = set(((1, 0), (0, -1)))

with open("input.txt", "r") as f:
    grid = [[c for c in line.strip()] for line in f.readlines()]
height, width = len(grid), len(grid[0])

def in_bounds(i, j):
    return 0 <= i < height and 0 <= j < width

def print_grid():
    prints = {"L": "┗", "|": "┃", "J": "┛", "F": "┏", "-": "━", "7": "┓", ".": "\033[91mX\033[0m", "#": " "}
    for l in grid:
        print(''.join([prints[x] for x in l]))

def hw(x):
    c = 0   
    while x:
        c += 1
        x &= x - 1
    return c

def match_set(s):
    match s:
        case SetDirections.UPRIGHT:
            return "L"
        case SetDirections.UPDOWN:
            return "|"
        case SetDirections.UPLEFT:
            return "J"
        case SetDirections.RIGHTDOWN:
            return "F"
        case SetDirections.RIGHTLEFT:
            return "-"
        case SetDirections.DOWNLEFT:
            return "7"
    raise ValueError("WTF")

def count():
    print_times = {"|" : 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
    total = 0
    for i in range(height):
        for j in range(width):
            if (c := grid[i][j]) in "L|JF-7":
                total += print_times[c] * (1000 * j + i + 1)
    return total

def rec_check(i, j):
    if grid[i][j] == ".":
        dot_neighbors = []
        real_directions = []
        potential_directions = []

        for k in range(4):
            connections = CONNECTIONS[k]
            di, dj = DIRS[k]
            ni, nj = i + di, j + dj
            if in_bounds(ni, nj):
                c = grid[ni][nj]
                if c in connections:
                    real_directions.append((di, dj))
                elif c == ".":
                    potential_directions.append((di, dj))
                    dot_neighbors.append((ni, nj))

        if len(real_directions) == 2:
            grid[i][j] = match_set(set(real_directions))
        elif len(real_directions) == 1 and len(potential_directions) == 1:
            grid[i][j] = match_set(set(real_directions + potential_directions))
        elif len(real_directions) == 0 and len(potential_directions) == 2:
            grid[i][j] = match_set(set(potential_directions))
        else:
            return

        for ni, nj in dot_neighbors:
            rec_check(ni, nj)

for i in range(height):
    for j in range(width):
        rec_check(i, j)

print_grid()
print(count())