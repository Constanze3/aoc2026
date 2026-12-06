import math

def longest_distance_from_any_corner(graph):
    corners = []
    for (node, neighbors) in graph.items():
        if len(neighbors) == 2:
            corners.append(node)

    all_distances = {}
    for corner in corners:
        distances = {}
        distances[corner] = 0
        explored = []
        queue = [corner]
        while 0 < len(queue):
            node = queue.pop(0)
            explored.append(node)

            distance_from_corner = distances[node] + 1

            neighbors = graph[node]
            for neighbor in neighbors:
                if neighbor not in distances or distances[neighbor] > distance_from_corner:
                    distances[neighbor] = distance_from_corner
                if not neighbor in explored and not neighbor in queue:
                    queue.append(neighbor)

        all_distances[corner] = distances

    result = {}
    for node in graph.keys():
        distance = max([all_distances[corner][node] for corner in corners])
        result[node] = distance

    return result

graph = {}
with open("input6.txt", "r") as f:
    for line in f.readlines():
        line = line.strip()
        parts = line.split("-")
        node = parts[0]
        node_neighbors = parts[1].split(",")

        if node not in graph:
            graph[node] = set()
        graph[node].update(node_neighbors)

        for neighbor in node_neighbors:
            if neighbor not in graph:
                graph[neighbor] = set()

            graph[neighbor].add(node)

ld = longest_distance_from_any_corner(graph)

center = min(ld.items(), key=lambda x: x[1])[0]
print(f"solution for 1: {center}")

positions = { center: (0, 0) }
nodes_by_position = { (0, 0): center }
sn = [x[0] for x in sorted(ld.items(), key=lambda x: x[1])]
cornerstones = [ sn[1] ]

def have_common_neighbor(x, y, exclude = []):
    for n1 in graph[x]:
        for n2 in graph[y]:
            if n1 == n2 and n1 not in exclude:
                return True
    return False

while len(cornerstones) < 4:
    last = cornerstones[-1]
    for cornerstone in sn[1:5]:
        if cornerstone in cornerstones:
            continue
        if have_common_neighbor(last, cornerstone, [ center ]):
            cornerstones.append(cornerstone)
            break

positions[cornerstones[0]] = (0, 1)
nodes_by_position[(0, 1)] = cornerstones[0]

positions[cornerstones[1]] = (1, 0)
nodes_by_position[(1, 0)] = cornerstones[1]

positions[cornerstones[2]] = (0, -1)
nodes_by_position[(0, -1)] = cornerstones[2]

positions[cornerstones[3]] = (-1, 0)
nodes_by_position[(-1, 0)] = cornerstones[3]

for node in sn:
    if node in positions:
        continue

    neighbors_with_positions = []
    for neighbor in graph[node]:
        if neighbor in positions:
            neighbors_with_positions.append(neighbor)

    if len(neighbors_with_positions) == 2:
        [n1, n2] = neighbors_with_positions
        p1 = positions[n1]
        p2 = positions[n2]

        tp1 = (p1[0], p2[1])
        tp2 = (p2[0], p1[1])

        if tp1 in nodes_by_position and not tp2 in nodes_by_position:
            tp = tp2
        elif tp2 in nodes_by_position and tp1 not in nodes_by_position:
            tp = tp1
        else:
            raise Exception("did not expect this")

        positions[node] = tp
        nodes_by_position[tp] = node
    elif len(neighbors_with_positions) == 1:
        n1 = neighbors_with_positions[0]
        p1 = positions[n1]

        if not ((p1[0] == 0) or (p1[1] == 0)):
            raise Exception("should not happen")

        if p1[0] > 0:
            p = (p1[0] + 1, 0)
        elif p1[0] < 0:
            p = (p1[0] - 1, 0)
        elif p1[1] > 0:
            p = (0, p1[1] + 1)
        elif p1[1] < 0:
            p = (0, p1[1] - 1)
        else:
            raise Exception("wow")

        positions[node] = p
        nodes_by_position[p] = node
    else:
        raise Exception("only 1 or 2 neighbors with positions should be possible")

    position = positions[node]
    if 41 <= position[0] or 41 <= position[1]:
        p = [ positions[n] for n in neighbors_with_positions ]
        raise Exception(f"{p} {node}, {position}")

def print_positions(positions):
    size = int(math.sqrt(len(positions)))
    grid = []
    for i in range(size):
        grid.append([])
        for j in range(size):
            grid[i].append(-1)

    offset = math.ceil(size / 2) - 1

    for (node, position) in positions.items():
        grid[position[1] + offset][position[0] + offset] = node

    for row in grid:
        for node in row:
            print(f"[{node:4}]", end="")
        print()

    print()

def rotate_positions():
    global positions
    for (node, position) in positions.items():
        positions[node] = (position[1], -position[0])

def flip_positions():
    global positions
    for (node, position) in positions.items():
        positions[node] = (-position[0], position[1])

# 1 = 11,20
# 2 = 10,22
# 3 = 12,20

# 7 = 12,22


def check(known, solve_for):
    root = positions[known[0][0]]
    offset = (known[0][1][0] - root[0], known[0][1][1] - root[1])

    for to_check in known[1:]:
        node = to_check[0]
        pos = positions[node]
        offset_pos = (pos[0] + offset[0], pos[1] + offset[1])
        if offset_pos[0] != to_check[1][0] or offset_pos[1] != to_check[1][1]:
            return False

    sf_pos = positions[solve_for]
    return (sf_pos[0] + offset[0], sf_pos[1] + offset[1])

def solve(known, solve_for):
    for i in range(4):
        rotate_positions()
        x = check(known, solve_for)
        if x:
            return x

    flip_positions()

    for i in range(4):
        rotate_positions()
        x = check(known, solve_for)
        if x:
            return x


known = [ ('1', (47, 30)), ('2', (29, 59)), ('3', (56, 35))]
solve_for = '2026'

print(solve(known, solve_for))
