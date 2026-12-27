
import os
import sys
import time
import tracemalloc
import pandas as pd
import matplotlib.pyplot as plt

sys.path.append(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from algorithms.bfs import bfs
from algorithms.dfs import dfs
from algorithms.ucs import ucs
from algorithms.dls import dls
from algorithms.ids import ids
from algorithms.greedy import greedy
from algorithms.astar import astar


# Unweighted Graph
unweighted_graph = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F", "G"],
    "D": [],
    "E": ["H"],
    "F": [],
    "G": ["H"],
    "H": []
}

# Weighted Graph
weighted_graph = {
    "A": [("B", 1), ("C", 4)],
    "B": [("D", 2), ("E", 5)],
    "C": [("F", 1), ("G", 3)],
    "D": [],
    "E": [("H", 2)],
    "F": [("H", 5)],
    "G": [("H", 1)],
    "H": []
}

# Heuristic Values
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


def measure_algorithm(name, algorithm, *args):

    tracemalloc.start()
    start_time = time.perf_counter()

    try:
        result = algorithm(*args)
    except Exception as error:
        tracemalloc.stop()
        print(f"{name} failed: {error}")
        return {
            "Algorithm": name,
            "Execution Time (ms)": 0,
            "Memory (KB)": 0,
            "Nodes Explored": 0,
            "Solution Cost": 0
        }

    execution_time = (time.perf_counter() - start_time) * 1000

    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    if not isinstance(result, dict):
        result = {}

    nodes = result.get(
        "nodes_explored",
        result.get("explored", result.get("nodes", 0))
    )

    path = result.get("path", result.get("solution", []))

    cost = result.get(
        "cost",
        result.get("solution_cost", max(0, len(path) - 1)
                   if isinstance(path, (list, tuple)) else 0)
    )

    return {
        "Algorithm": name,
        "Execution Time (ms)": round(execution_time, 4),
        "Memory (KB)": round(peak / 1024, 2),
        "Nodes Explored": len(nodes) if isinstance(nodes, (list, set, tuple)) else nodes,
        "Solution Cost": cost
    }


def run_comparison():

    print("\n========== PERFORMANCE ANALYSIS ==========\n")

    algorithms = [
        ("BFS", bfs, (unweighted_graph, "A", "H")),
        ("DFS", dfs, (unweighted_graph, "A", "H")),
        ("UCS", ucs, (weighted_graph, "A", "H")),
        ("DLS", dls, (unweighted_graph, "A", "H", 5)),
        ("IDS", ids, (unweighted_graph, "A", "H", 5)),
        ("Greedy", greedy, (unweighted_graph, heuristic, "A", "H")),
        ("A*", astar, (weighted_graph, heuristic, "A", "H"))
    ]

    results = []

    for name, algorithm, args in algorithms:
        print(f"Running {name}...")

        result = measure_algorithm(name, algorithm, *args)
        results.append(result)

    df = pd.DataFrame(results)

    print("\n========== PERFORMANCE RESULTS ==========\n")
    print(df.to_string(index=False))

    # Save CSV
    os.makedirs("results", exist_ok=True)

    df.to_csv(
        "results/performance_results.csv",
        index=False
    )

    # Execution Time Graph
    plt.figure(figsize=(10, 6))
    plt.bar(df["Algorithm"], df["Execution Time (ms)"])
    plt.title("Algorithm Execution Time")
    plt.xlabel("Algorithms")
    plt.ylabel("Time (ms)")
    plt.tight_layout()
    plt.savefig("results/execution_time.png")
    plt.close()

    # Memory Comparison Graph
    plt.figure(figsize=(10, 6))
    plt.bar(df["Algorithm"], df["Memory (KB)"])
    plt.title("Algorithm Memory Consumption")
    plt.xlabel("Algorithms")
    plt.ylabel("Memory (KB)")
    plt.tight_layout()
    plt.savefig("results/memory_comparison.png")
    plt.close()

    # Nodes Explored Graph
    plt.figure(figsize=(10, 6))
    plt.bar(df["Algorithm"], df["Nodes Explored"])
    plt.title("Nodes Explored Comparison")
    plt.xlabel("Algorithms")
    plt.ylabel("Nodes Explored")
    plt.tight_layout()
    plt.savefig("results/nodes_explored.png")
    plt.close()

    print("\nPerformance analysis completed!")
    print("CSV saved: results/performance_results.csv")
    print("Graphs saved successfully!")


if __name__ == "__main__":
    run_comparison()
