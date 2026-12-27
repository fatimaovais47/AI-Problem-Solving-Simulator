
from collections import deque
import time
import tracemalloc


def bfs(graph, start, goal):
    start_time = time.perf_counter()
    tracemalloc.start()

    queue = deque([[start]])
    visited = set()
    nodes_explored = 0

    while queue:
        path = queue.popleft()
        node = path[-1]

        if node in visited:
            continue

        visited.add(node)
        nodes_explored += 1

        if node == goal:
            current, peak = tracemalloc.get_traced_memory()
            tracemalloc.stop()

            return {
                "algorithm": "BFS",
                "path": path,
                "path_cost": len(path) - 1,
                "nodes_explored": nodes_explored,
                "execution_time": time.perf_counter() - start_time,
                "memory_bytes": peak
            }

        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                queue.append(path + [neighbor])

    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return {
        "algorithm": "BFS",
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
        "G": [],
        "H": []
    }

    result = bfs(graph, "A", "H")
    print("BFS Result:", result)
