import heapq
import math
import sys
from typing import Dict, Generator, List, Tuple

class Vec:
    def __init__(self, x, y) -> None:
        self.x = x
        self.y = y

    def add(self, other):
        if not isinstance(other, Vec):
            raise Exception("other should be a Vec")

        return Vec(self.x + other.x, self.y + other.y)

    def euclidean(self, other) -> float:
        if not isinstance(other, Vec):
            raise Exception("other should be a Vec")

        dx = self.x - other.x
        dy = self.y - other.y

        return math.sqrt(dx ** 2 + dy ** 2)

    def __hash__(self) -> int:
        return hash((self.x, self.y))

    def __eq__(self, value: object, /) -> bool:
        if not isinstance(value, Vec):
            raise Exception("other should be a Vec")

        return self.x == value.x and self.y == value.y

    def __lt__(self, other) -> bool:
        return self.x < other.x or self.x == other.x and self.y < other.y

    def __str__(self) -> str:
        return repr(self)

    def __repr__(self) -> str:
        return str((self.x, self.y))

class Region:
    grid: List[List[str]]
    height: int
    width: int
    robots: List[Vec]
    shelters: List[Vec]

    def __init__(self, grid: List[List[str]]) -> None:
        self.grid = grid
        self.height = len(grid)
        self.width = len(grid[0])

        self.robots = []
        self.shelters = []

        for j in range(self.height):
            for i in range(self.width):
                tile = self.grid[j][i]
                if tile == '@':
                    self.robots.append(Vec(i, j))
                elif tile == 'S':
                    self.shelters.append(Vec(i, j))

    def free_neighbors(self, position: Vec) -> Generator[Vec, None, None]:
        for offset in [Vec(-1, 0), Vec(0, -1), Vec(1, 0), Vec(0, 1)]:
            neighbor = position.add(offset)
            if neighbor.x < 0 or neighbor.y < 0 or self.width <= neighbor.x or self.height <= neighbor.y:
                continue

            if self.grid[neighbor.y][neighbor.x] != '#':
                yield neighbor

    def __str__(self) -> str:
        return repr(self)

    def __repr__(self) -> str:
        return '\n'.join([''.join(row) for row in self.grid])

def len_shortest_paths_to_shelters(region: Region):
    result: Dict[Vec, Dict[Vec, int]] = {}

    for robot in region.robots:
        result[robot] = {}

        distances: Dict[Vec, int] = {}
        distances[robot] = 0

        for shelter in region.shelters:
            explored = [robot]
            queue: List[Tuple[float, Vec]] = [(shelter.euclidean(robot), robot)]
            heapq.heapify(queue)

            shelter_found = False
            i = 0
            while 0 < len(queue):
                (_, position)= heapq.heappop(queue)

                for neighbor in region.free_neighbors(position):
                    if neighbor in explored:
                        continue

                    distance = distances[position] + 1
                    distances[neighbor] = distance
                    if neighbor == shelter:
                        shelter_found = True
                        result[robot][shelter] = distance
                        break

                    euclidean_distance = shelter.euclidean(neighbor)
                    heapq.heappush(queue, (distance + euclidean_distance, neighbor))
                    explored.append(neighbor)

    return result

with open('input10.txt', 'r') as f:
    regions: List[Region] = []

    grid: List[List[str]] = []
    for line in f.readlines():
        line = line.strip()

        if line == '':
            regions.append(Region(grid))
            grid = []
        else:
            grid.append(list(line))
    regions.append(Region(grid))


def minimum_sum(
    len_paths: Dict[Vec, Dict[Vec, int]],
    remaining_robots: List[Vec],
    taken_shelters: List[Vec] = [],
    current_sum: int = 0,
    best_sum: int = sys.maxsize
) -> int:
    if len(remaining_robots) == 0:
        return current_sum

    robot = remaining_robots[0]
    best_result = best_sum
    for shelter, length in len_paths[robot].items():
        if shelter in taken_shelters:
            continue

        new_sum = current_sum + length
        if best_sum and best_sum < new_sum:
            continue

        new_taken_shelters = list(taken_shelters)
        new_taken_shelters.append(shelter)
        result = minimum_sum(
            len_paths,
            remaining_robots[1:],
            new_taken_shelters,
            new_sum,
            best_sum
        )

        if result < best_result:
            best_result = result

    return best_result

product = 1
for region in regions:

    # Consider comining regions into 1 super region for routing robots at the same time?

    len_paths = len_shortest_paths_to_shelters(region)
    min_sum = minimum_sum(len_paths, region.robots)

    product *= min_sum

print(product)



