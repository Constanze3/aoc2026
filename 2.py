import time

def solve2(pattern, goals):
    goals = list(goals)
    positions = {}
    for i, pos in enumerate(pattern):
        positions[pos] = i

    distance_traveled = 0
    current_pos = 0
    current_index = 0

    while current_index < len(goals):
        best_distance = 0
        best_goal = None
        best_goal_pos = 0
        best_goal_index = current_index
        for i, goal in enumerate(goals[current_index:]):
            # print((i, goal))
            goal_pos = positions[goal]
            distance = goal_pos - current_pos

            if distance <= 0:
                distance = len(positions) + distance

            if best_distance < distance:
                best_distance = distance
                best_goal = goal
                best_goal_pos = goal_pos
                best_goal_index = current_index + i

        # print(current_pos)
        # print(goal_pos)
        # print(distance)
        # print()

        goals[current_index], goals[best_goal_index] = goals[best_goal_index], goals[current_index]
        # print(goals)

        current_pos = best_goal_pos
        distance_traveled += best_distance
        current_index += 1

    return distance_traveled

pattern = "roygbv"
with open("input2.txt", "r") as file:
    goals = file.readline().strip()

start = time.perf_counter()
solution = solve2(pattern, goals)
end = time.perf_counter()
print(solution)
print(f"{(end - start) * 1e6:.1f} µs")
