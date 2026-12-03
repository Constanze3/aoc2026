import math
from functools import cmp_to_key

def solve1(map, steps):
    height = len(map)
    width = len(map[0])

    count = 0
    for j in range(height):
        for i in range(width):
            count += check_squares_with_steps(i, j, map, height, width, steps)

    return count

def check_squares(x, y, map, height, width):
    if map[y][x] != "#":
        return 0

    count = 0
    max_r = min(width - x, height - y)
    for r in range(1, max_r):
        x_o = x + r
        y_o = y + r

        p2 = map[y_o][x] == "#"
        p3 = map[y][x_o] == "#"
        p4 = map[y_o][x_o] == "#"

        if p2 and p3 and p4:
            print([x, y, x_o, y_o])
            count += 1

    return count

def compare_points(a, b):
    if a[0] < b[0]:
        return -1;
    elif a[0] == b[0] and a[1] < b[1]:
        return -1;
    elif a[0] == b[0] and a[1] == b[1]:
        return 0
    else:
        return 1;

def check_squares_with_steps(x, y, map, height, width, steps):
    if map[y][x] != "#":
        return 0

    squares = set()
    for step in steps:
        other_step = (step[1], -step[0])

        step_times = 0
        while True:
            step_times += 1
            p1 = (x + step_times * step[0], y + step_times * step[1])
            p2 = (x + step_times * other_step[0], y + step_times * other_step[1])
            p3 = (x + step_times * (step[0] + other_step[0]), y + step_times * (step[1] + other_step[1]))

            if outside_map(p1, width, height) or outside_map(p2, width, height) or outside_map(p3, width, height):
                break

            p1_is_tree = map[p1[1]][p1[0]] == "#"
            p2_is_tree = map[p2[1]][p2[0]] == "#"
            p3_is_tree = map[p3[1]][p3[0]] == "#"

            if p1_is_tree and p2_is_tree and p3_is_tree:
                square = [(x, y), p1, p2, p3]
                square = tuple(sorted(square, key=cmp_to_key(compare_points)))
                squares.add(square)

    # for e in squares:
    #     print(e)
    return len(squares)

def outside_map(point, width, height):
    return point[0] < 0 or point[1] < 0 or width <= point[0] or height <= point[1]


with open("input3.txt", "r") as f:
    map = [l.strip() for l in f.readlines()]

def rotated_steps(height, width):
    possible_steps = []
    max_incline = width

    for i in range(max_incline + 1):
        for j in range(1, max_incline + 1):
            possible_steps.append((i, j))

    return possible_steps

# wrong
def same_as_existing_step(step, existing_steps):
    ss = [step, (step[1], -step[0])]
    # print(existing_steps)
    # print(ss)
    # print()
    for s in ss:
        for e in existing_steps:
            if (s[0] == e[0] or (e[0] != 0 and s[0] % e[0] == 0)) and (s[1] == e[1] or (e[1] != 0 and s[1] % e[1] == 0)):
                return True
            # if (s[0] == e[0] or (s[0] != 0 and e[0] % s[0] == 0)) and (s[1] == e[1] or (s[1] != 0 and e[1] % s[1] == 0)):
            #     return True
    return False

def grid_steps():
    return [(0, 1)]

r_steps = rotated_steps(len(map), len(map[0]))
print(r_steps)
solution = solve1(map, r_steps)
print(solution)
