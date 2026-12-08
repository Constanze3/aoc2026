from os import waitid

# TODO create Coord type

tiles = ['|', '-', 'F', '7', 'L', 'J']

connectivity = {
    None: [],
    '#': [],
    '|': ['a', 'b'],
    '-': ['l', 'r'],
    'F': ['b', 'r'],
    '7': ['b', 'l'],
    'L': ['a', 'r'],
    'J': ['a', 'l']
}

base_cost = {
    '.': 0,
    '#': 0,
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13
}

def opposite(d):
    if d == 'a':
        return 'b'
    elif d == 'b':
        return 'a'
    elif d == 'l':
        return 'r'
    elif d == 'r':
        return 'l'

def match(tile1, tile2, d):
    if tile1 == "." or tile2 == ".":
        return True

    c1 = connectivity[tile1]
    c2 = connectivity[tile2]

    r = True
    if d in c1 and opposite(d) not in c2:
        r = False
    if d not in c1 and opposite(d) in c2:
        r = False

    return r

class Mainboard:
    def __init__(self, grid):
        self.grid = grid
        self.width = len(grid[0])
        self.height = len(grid)

        already_set = []
        self.filled_count = 0
        for i in range(self.width):
            for j in range(self.height):
                tile = self.get(i, j)
                if tile != '.':
                    self.filled_count += 1

                if tile in tiles:
                    already_set.append((i, j))

        self.segments = {}
        for tile_pos in already_set:
            (start, end) = self.segment_ends(tile_pos)
            if frozenset([start, end]) not in self.segments:
                self.segments[frozenset([start, end])] = True

    def segment_ends(self, pos, source=None):
        # TODO
        return ((0, 0), (1, 1))

    def get(self, x, y):
        if x < 0 or y <0:
            return None

        if self.width <= x or self.height <= y:
            return None

        return self.grid[y][x]

    def try_set(self, x, y, tile):
        if tile not in tiles:
            raise ValueError('Only tiles can be used for set')

        current = self.grid[y][x]
        if current != '.':
            raise ValueError('Only damaged traces can be set')

        self.grid[y][x] = tile
        self.filled_count += 1

        if self.filled():
            return True

        neighbors = self.connected_neighbor_positions(x, y, tile)
        if len(neighbors) == 2:
            [neighbor1, neighbor2] = neighbors

            ends1 = self.segment_ends(neighbor1, source=(x, y))
            ends2 = self.segment_ends(neighbor2, source=(x, y))

            # Both neighbors match the same segment, setting the tile would create a closed sub-loop.
            if frozenset(ends1) == frozenset(ends2):
                return False

            # Merge the 2 segments

            self.segments.pop(frozenset(ends1))
            self.segments.pop(frozenset(ends2))

            (towards_end1, other_end1) = ends1
            (towards_end2, other_end2) = ends2

            self.segments[frozenset([towards_end1, towards_end2])] = True
        elif len(neighbors) > 2:
            raise Exception('All wires have at most 2 endings')

        return True

    def clear(self, x, y):
        current = self.grid[y][x]
        if current not in tiles:
            raise ValueError('Only tiles can be cleared')

        neighbors = self.connected_neighbor_positions(x, y, tile)
        if len(neighbors) == 2:
            # Break segment

            [neighbor1, neighbor2] = neighbors

            ends1 = self.segment_ends(neighbor1, source=(x, y))
            ends2 = self.segment_ends(neighbor2, source=(x, y))

            if frozenset(ends1) != frozenset(ends2):
                raise Exception("Should be in the same segment")

            (towards_end1, other_end1) = ends1
            (towards_end2, other_end2) = ends2

            self.segments.pop(ends1)
            self.segments[frozenset([towards_end1, neighbor1])] = True
            self.segments[frozenset([towards_end2, neighbor2])] = True

        elif len(neighbors) > 2:
            raise Exception('All wires have at most 2 endings')

        self.grid[y][x] = '.'
        self.filled_count -= 1

    def is_filled(self, x, y):
        tile = self.grid[y][x]
        return tile != '.'

    def possible(self, x, y):
        tile = self.get(x, y)
        if tile != '.':
            raise ValueError("Only damaged traces may have possible values")

        above = self.get(x, y - 1)
        below = self.get(x, y + 1)
        left = self.get(x - 1, y)
        right = self.get(x + 1, y)

        neighbors = {
            'a': above,
            'b': below,
            'l': left,
            'r': right
        }

        result = []
        for tile in tiles:
            fits = True
            for d, neighbor in neighbors.items():
                m = match(tile, neighbor, d)
                if not m:
                    fits = False
                    break

            if fits:
                result.append(tile)

        return result

    def unique(self, x, y):
        tile = self.get(x, y)
        if tile != '.':
            return None

        possible = self.possible(x, y)
        if len(possible) == 1:
            return possible[0]
        else:
            return None

    def cost(self, x, y):
        tile = self.get(x, y)
        if tile is None:
            raise ValueError("Attempted to get cost of non-existent tile")
        return base_cost[tile] * (1 + y + x * 1000)

    def filled(self):
        return self.filled_count == self.width * self.height

    def connected_neighbor_positions(self, x, y, tile):
        result = []
        for d in connectivity[tile]:
            position = None
            if d == 'a':
                position = self.get(x, y - 1)
            elif d == 'b':
                position = self.get(x, y + 1)
            elif d == 'l':
                position = self.get(x - 1, y)
            elif d == 'r':
                position = self.get(x + 1, y)
            else:
                raise Exception('Invalid direction label')

            if position:
                result.append(position)

        return result

    def __str__(self) -> str:
        return "\n".join(["".join(row) for row in self.grid])

    def __repr__(self) -> str:
        return str(self)

grid = []
with open('input9.txt', 'r') as f:
    for line in f.readlines():
        row = []
        for tile in line.strip():
            row.append(tile)
        grid.append(row)

mainboard = Mainboard(grid)

resolved = True
while resolved:
    resolved = False
    print(mainboard)
    print()
    for i in range(mainboard.width):
        for j in range(mainboard.height):
            unique = mainboard.unique(i, j)
            if unique:
                mainboard.set(i, j, unique)
                resolved = True

def backtrack(mainboard, i):
    y = i // mainboard.width
    x = i % mainboard.width

    if mainboard.filled():
        return True

    if mainboard.is_filled(x, y):
        if backtrack(mainboard, i + 1):
            return True
    else:
        for possible in mainboard.possible(x, y):
            mainboard.set(x, y, possible)
            if backtrack(mainboard, i + 1):
                return True
            mainboard.clear(x, y)

        return False

if not backtrack(mainboard, 0):
    raise Exception("Impossible to fill mainboard")

total_cost = 0
for i in range(mainboard.width):
    for j in range(mainboard.height):
        total_cost += mainboard.cost(i, j)

print(mainboard)
print(total_cost)
