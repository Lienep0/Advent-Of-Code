from collections import defaultdict

# Idée : Tous les noeuds commencent à 1, puis tout le monde se prend la somme des valeurs de ses voisins jusqu'à ce qu'il y ait un seul max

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

values = [1 for _ in range(totalsize)]
while True:
    new_values = [1 for _ in range(totalsize)]
    for node, neighbors in links.items():
        new_values[node - 1] = sum(values[neighbor - 1] for neighbor in neighbors)
    values = new_values
    if values.count(max(values)) == 1:
        print(values.index(max(values)) + 1)
        exit()