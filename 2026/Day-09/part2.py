import copy
from itertools import combinations
import sys

# UP, RIGHT, DOWN, LEFT
DIRECTIONS = [(-1, 0), (0, 1), (1, 0), (0, -1)]
CONNECTIONS = ["|7F", "-7J", "|LJ", "-LF"]
POSSIBILITIES = "L|JF-7"

class SetDirections:
    UPRIGHT = set(((-1, 0), (0, 1)))
    UPDOWN = set(((-1, 0), (1, 0)))
    UPLEFT = set(((-1, 0), (0, -1)))
    RIGHTDOWN = set(((0, 1), (1, 0)))
    RIGHTLEFT = set(((0, 1), (0, -1)))
    DOWNLEFT = set(((1, 0), (0, -1)))

symbol_to_direction = {
    "L": SetDirections.UPRIGHT,
    "|": SetDirections.UPDOWN,
    "J": SetDirections.UPLEFT,
    "F": SetDirections.RIGHTDOWN,
    "-": SetDirections.RIGHTLEFT,
    "7": SetDirections.DOWNLEFT
}

with open("input.txt", "r") as f:
    grid = [[c for c in line.strip()] for line in f.readlines()]
sys.setrecursionlimit(100_000)

def in_bounds(i, j, grid):
    return 0 <= i < len(grid) and 0 <= j < len(grid[0])

def print_grid(grid):
    prints = {"L": "┗", "|": "┃", "J": "┛", "F": "┏", "-": "━", "7": "┓", ".": "\033[91mX\033[0m", "#": " "}
    for l in grid:
        print(''.join([prints[x] for x in l]))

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

    print(s)
    raise ValueError("WTF")

def count(grid):
    print_times = {"|" : 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
    total = 0
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if (c := grid[i][j]) in POSSIBILITIES:
                total += print_times[c] * (1000 * j + i + 1)
    return total

def explore_around(i, j, grid):
    dot_neighbors = []
    real_directions = []
    potential_directions = []

    for k in range(4):
        connections = CONNECTIONS[k]
        di, dj = DIRECTIONS[k]
        ni, nj = i + di, j + dj
        if in_bounds(ni, nj, grid):
            c = grid[ni][nj]
            if c in connections:
                real_directions.append((di, dj))
            elif c == ".":
                potential_directions.append((di, dj))
                dot_neighbors.append((ni, nj))
    
    return real_directions, potential_directions, dot_neighbors

def rec_check(i, j, grid):
    if grid[i][j] == ".":
        real_directions, potential_directions, dot_neighbors = explore_around(i, j, grid)

        if len(real_directions) == 2:
            grid[i][j] = match_set(set(real_directions))
        elif len(real_directions) == 1 and len(potential_directions) == 1:
            grid[i][j] = match_set(set(real_directions + potential_directions))
        elif len(real_directions) == 0 and len(potential_directions) == 2:
            grid[i][j] = match_set(set(potential_directions))
        else:
            return

        for ni, nj in dot_neighbors:
            rec_check(ni, nj, grid)

hashtag_count = 0
for i in range(len(grid)):
    for j in range(len(grid[0])):
        hashtag_count += grid[i][j] == "#"
        rec_check(i, j, grid)

def possibilities(i, j, grid):
    # Renvoie toutes les possibilités de "L|JF-7" qui sont mettables à l'endroit i, j
    real, pot, _ = explore_around(i, j, grid)
    if len(real) > 2:
        return []
    if len(real) == 2:
        return [match_set(set(real))]
    if len(real) == 1:
        return [match_set({real[0], d}) for d in pot]
    return [match_set(set(pair)) for pair in combinations(pot, 2)]

def explore_pipe(i, j, grid, marked):
    # Explores a pipe at i, j on the grid
    # Adds all explored tiles to marked
    # returns if the pipe was a loop

    def rec_explore_pipe(old_i, old_j, i, j):
        if grid[i][j] == ".":
            return False

        if (i, j) in marked:
            return True
        
        marked.add((i, j))
        directions = symbol_to_direction[grid[i][j]]

        a = True
        for di, dj in directions:
            ni, nj = i + di, j + dj
            if in_bounds(ni, nj, grid) and (ni, nj) != (old_i, old_j):
                a &= rec_explore_pipe(i, j, ni, nj)
        return a
    
    return rec_explore_pipe(-1, -1, i, j)

def check_grid(grid):
    # Part du coin en haut à gauche et parcours tout les tuyaux. Si il trouve une boucle et qu'elle n'a pas la taille de la boulcle finale, tout est perdu
    marked = set()

    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if (i, j) not in marked and grid[i][j] not in ".#":
                # print(f"Checked for a pipe at {i, j}")
                is_loop = explore_pipe(i, j, grid, marked)
                # print(f"New marked : {marked}")
                if is_loop:
                    return len(marked) == len(grid) * len(grid[0]) - hashtag_count
    return True

print_grid(grid)

for i in range(len(grid)):
    for j in range(len(grid[0])):
        if grid[i][j] == ".":
            valid_grids = []
            for p in possibilities(i, j, grid):
                new_grid = [row[:] for row in grid]
                new_grid[i][j] = p
                for di, dj in DIRECTIONS:
                    ni, nj = i + di, j + dj
                    if in_bounds(ni, nj, new_grid):
                        rec_check(ni, nj, new_grid)
                if check_grid(new_grid):
                    valid_grids.append(new_grid)
            if len(valid_grids) == 1:
                grid = valid_grids[0]

print_grid(grid)

for i in range(len(grid)):
    for j in range(len(grid[0])):
        if grid[i][j] == ".":
            valid_grids = []
            for p in possibilities(i, j, grid):
                new_grid = [row[:] for row in grid]
                new_grid[i][j] = p
                for di, dj in DIRECTIONS:
                    ni, nj = i + di, j + dj
                    if in_bounds(ni, nj, new_grid):
                        rec_check(ni, nj, new_grid)
                if check_grid(new_grid):
                    valid_grids.append(new_grid)
            if len(valid_grids) == 1:
                grid = valid_grids[0]

print_grid(grid)

for i in range(len(grid)):
    for j in range(len(grid[0])):
        if grid[i][j] == ".":
            valid_grids = []
            for p in possibilities(i, j, grid):
                new_grid = [row[:] for row in grid]
                new_grid[i][j] = p
                for di, dj in DIRECTIONS:
                    ni, nj = i + di, j + dj
                    if in_bounds(ni, nj, new_grid):
                        rec_check(ni, nj, new_grid)
                if check_grid(new_grid):
                    valid_grids.append(new_grid)
            if len(valid_grids) == 1:
                grid = valid_grids[0]

print_grid(grid)
print(count(grid))

# Do it 3 times cause I'm lazy and it doesn't work the first time lmao gottem
# I could also use union find because there's no backtracking but I'm lazy (again)