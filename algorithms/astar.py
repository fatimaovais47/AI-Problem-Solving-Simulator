
import heapq
import time
import tracemalloc


def astar(graph, heuristic, start, goal):
    start_time = time.perf_counter()
    tracemalloc.start()

    priority_queue = [(heuristic[start], 0, start, [start])]
    visited = {}
    nodes_explored = 0

    while priority_queue:
        f_cost, g_cost, node, path = heapq.heappop(priority_queue)

        if node in visited and visited[node] <= g_cost:
            continue

        visited[node] = g_cost
        nodes_explored += 1

        if node == goal:
            _, peak = tracemalloc.get_traced_memory()
            tracemalloc.stop()

            return {
                "algorithm": "A* Search",
                "path": path,
                "path_cost": g_cost,
                "nodes_explored": nodes_explored,
                "execution_time": time.perf_counter() - start_time,
                "memory_bytes": peak
            }

        for neighbor, edge_cost in graph.get(node, []):
            new_g = g_cost + edge_cost
            new_f = new_g + heuristic[neighbor]

            if neighbor not in visited or new_g < visited[neighbor]:
                heapq.heappush(
                    priority_queue,
                    (new_f, new_g, neighbor, path + [neighbor])
                )

    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return {
        "algorithm": "A* Search",
        "path": None,
        "path_cost": None,
        "nodes_explored": nodes_explored,
        "execution_time": time.perf_counter() - start_time,
        "memory_bytes": peak
    }


if __name__ == "__main__":

    graph = {
        "A": [("B", 1), ("C", 4)],
        "B": [("D", 2), ("E", 5)],
        "C": [("F", 1), ("G", 3)],
        "D": [],
        "E": [("H", 2)],
        "F": [("H", 5)],
        "G": [("H", 1)],
        "H": []
    }

    heuristic = {
        "A": 5,
        "B": 5,
        "C": 4,
        "D": 3,
        "E": 2,
        "F": 5,
        "G": 1,
        "H": 0
    }

    result = astar(graph, heuristic, "A", "H")
    print("A* Result:", result)
