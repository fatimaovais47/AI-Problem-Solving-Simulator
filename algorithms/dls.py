
import time
import tracemalloc


def dls(graph, start, goal, limit):
    start_time = time.perf_counter()
    tracemalloc.start()

    stack = [(start, [start], 0)]
    nodes_explored = 0

    while stack:
        node, path, depth = stack.pop()
        nodes_explored += 1

        if node == goal:
            _, peak = tracemalloc.get_traced_memory()
            tracemalloc.stop()

            return {
                "algorithm": "DLS",
                "path": path,
                "path_cost": len(path) - 1,
                "nodes_explored": nodes_explored,
                "execution_time": time.perf_counter() - start_time,
                "memory_bytes": peak
            }

        if depth < limit:
            for neighbor in reversed(graph.get(node, [])):
                if neighbor not in path:
                    stack.append(
                        (neighbor, path + [neighbor], depth + 1)
                    )

    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return {
        "algorithm": "DLS",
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

    result = dls(graph, "A", "H", 3)
    print("DLS Result:", result)
