
import heapq
import time
import tracemalloc


def ucs(graph, start, goal):
    start_time = time.perf_counter()
    tracemalloc.start()

    priority_queue = [(0, start, [start])]
    visited = {}
    nodes_explored = 0

    while priority_queue:
        cost, node, path = heapq.heappop(priority_queue)

        if node in visited and visited[node] <= cost:
            continue

        visited[node] = cost
        nodes_explored += 1

        if node == goal:
            current, peak = tracemalloc.get_traced_memory()
            tracemalloc.stop()

            return {
                "algorithm": "UCS",
                "path": path,
                "path_cost": cost,
                "nodes_explored": nodes_explored,
                "execution_time": time.perf_counter() - start_time,
                "memory_bytes": peak
            }

        for neighbor, edge_cost in graph.get(node, []):
            new_cost = cost + edge_cost

            if neighbor not in visited or new_cost < visited[neighbor]:
                heapq.heappush(
                    priority_queue,
                    (new_cost, neighbor, path + [neighbor])
                )

    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return {
        "algorithm": "UCS",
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

    result = ucs(graph, "A", "H")

    print("UCS Result:", result)
