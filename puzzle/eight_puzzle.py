
import heapq
import time
import tracemalloc
from collections import deque

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)


def get_neighbors(state):
    zero = state.index(0)
    row, col = divmod(zero, 3)

    moves = []

    directions = [
        (-1, 0), (1, 0), (0, -1), (0, 1)
    ]

    for dr, dc in directions:
        nr, nc = row + dr, col + dc

        if 0 <= nr < 3 and 0 <= nc < 3:
            new_zero = nr * 3 + nc
            new_state = list(state)

            new_state[zero], new_state[new_zero] = (
                new_state[new_zero], new_state[zero]
            )

            moves.append(tuple(new_state))

    return moves


def manhattan(state):
    distance = 0

    for index, tile in enumerate(state):
        if tile == 0:
            continue

        current_row, current_col = divmod(index, 3)
        goal_row, goal_col = divmod(tile - 1, 3)

        distance += (
            abs(current_row - goal_row)
            + abs(current_col - goal_col)
        )

    return distance


def reconstruct_path(parent, state):
    path = []

    while state is not None:
        path.append(state)
        state = parent[state]

    return path[::-1]


def bfs(start):
    start_time = time.perf_counter()
    tracemalloc.start()

    queue = deque([start])
    parent = {start: None}
    explored = 0

    while queue:
        state = queue.popleft()
        explored += 1

        if state == GOAL:
            path = reconstruct_path(parent, state)
            _, peak = tracemalloc.get_traced_memory()
            tracemalloc.stop()

            return {
                "algorithm": "BFS",
                "path": path,
                "moves": len(path) - 1,
                "nodes_explored": explored,
                "execution_time": time.perf_counter() - start_time,
                "memory_bytes": peak
            }

        for neighbor in get_neighbors(state):
            if neighbor not in parent:
                parent[neighbor] = state
                queue.append(neighbor)

    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return None


def astar(start):
    start_time = time.perf_counter()
    tracemalloc.start()

    counter = 0
    pq = [(manhattan(start), 0, counter, start)]

    parent = {start: None}
    cost = {start: 0}
    explored = 0

    while pq:
        f, g, _, state = heapq.heappop(pq)

        if g != cost[state]:
            continue

        explored += 1

        if state == GOAL:
            path = reconstruct_path(parent, state)
            _, peak = tracemalloc.get_traced_memory()
            tracemalloc.stop()

            return {
                "algorithm": "A*",
                "path": path,
                "moves": len(path) - 1,
                "nodes_explored": explored,
                "execution_time": time.perf_counter() - start_time,
                "memory_bytes": peak
            }

        for neighbor in get_neighbors(state):
            new_g = g + 1

            if new_g < cost.get(neighbor, float("inf")):
                cost[neighbor] = new_g
                parent[neighbor] = state
                counter += 1

                new_f = new_g + manhattan(neighbor)

                heapq.heappush(
                    pq, (new_f, new_g, counter, neighbor)
                )

    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return None


def print_result(result):
    if result is None:
        print("No solution found.")
        return

    print("\nAlgorithm:", result["algorithm"])
    print("Moves:", result["moves"])
    print("Nodes Explored:", result["nodes_explored"])
    print("Execution Time:", result["execution_time"])
    print("Memory:", result["memory_bytes"], "bytes")

    print("\nSolution Path:")

    for step, state in enumerate(result["path"]):
        print(f"\nStep {step}")

        for i in range(0, 9, 3):
            print(state[i:i + 3])


if __name__ == "__main__":

    initial_state = (
        1, 2, 3,
        4, 0, 6,
        7, 5, 8
    )

    print("INITIAL STATE:")
    for i in range(0, 9, 3):
        print(initial_state[i:i + 3])

    print("\n========== BFS ==========")
    print_result(bfs(initial_state))

    print("\n========== A* ==========")
    print_result(astar(initial_state))
