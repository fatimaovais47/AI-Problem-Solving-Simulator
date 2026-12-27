
import heapq
import time
import tracemalloc


def greedy(graph, heuristic, start, goal):
    start_time = time.perf_counter()
    tracemalloc.start()

    priority_queue = [(heuristic[start], start, [start])]
    visited = set()
    nodes_explored = 0

    while priority_queue:
        _, node, path = heapq.heappop(priority_queue)

        if node in visited:
            continue

        visited.add(node)
        nodes_explored += 1

        if node == goal:
            _, peak = tracemalloc.get_traced_memory()
            tracemalloc.stop()

            return {
                "algorithm": "Greedy Best First Search",
                "path": path,
                "path_cost": len(path) - 1,
                "nodes_explored": nodes_explored,
                "execution_time": time.perf_counter() - start_time,
                "memory_bytes": peak
            }

        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                heapq.heappush(
                    priority_queue,
                    (heuristic[neighbor], neighbor, path + [neighbor])
                )

    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return {
        "algorithm": "Greedy Best First Search",
        "path": None,
        "path_cost": None,
        "nodes_explored": nodes_explored,
        "execution_time": time.perf_counter() - start_time,
        "memory_bytes": peak
    }


if __name__ == "__main__":

    graph = {
        "A": ["B", "C"],
        "B": ["D", "E"],
        "C": ["F", "G"],
        "D": [],
        "E": ["H"],
        "F": [],
        "G": ["H"],
        "H": []
    }

    heuristic = {
        "A": 7,
        "B": 6,
        "C": 4,
        "D": 5,
        "E": 2,
        "F": 3,
        "G": 1,
        "H": 0
    }

    result = greedy(graph, heuristic, "A", "H")
    print("Greedy Result:", result)
