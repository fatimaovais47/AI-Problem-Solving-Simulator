
import time
import tracemalloc


def depth_limited_search(graph, start, goal, limit):
    stack = [(start, [start], 0)]
    nodes_explored = 0

    while stack:
        node, path, depth = stack.pop()
        nodes_explored += 1

        if node == goal:
            return path, nodes_explored

        if depth < limit:
            for neighbor in reversed(graph.get(node, [])):
                if neighbor not in path:
                    stack.append(
                        (neighbor, path + [neighbor], depth + 1)
                    )

    return None, nodes_explored


def ids(graph, start, goal, max_depth):
    start_time = time.perf_counter()
    tracemalloc.start()

    total_nodes = 0

    for limit in range(max_depth + 1):
        path, explored = depth_limited_search(
            graph, start, goal, limit
        )

        total_nodes += explored

        if path is not None:
            _, peak = tracemalloc.get_traced_memory()
            tracemalloc.stop()

            return {
                "algorithm": "IDS",
                "path": path,
                "path_cost": len(path) - 1,
                "nodes_explored": total_nodes,
                "execution_time": time.perf_counter() - start_time,
                "memory_bytes": peak
            }

    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return {
        "algorithm": "IDS",
        "path": None,
        "path_cost": None,
        "nodes_explored": total_nodes,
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

    result = ids(graph, "A", "H", 5)
    print("IDS Result:", result)
