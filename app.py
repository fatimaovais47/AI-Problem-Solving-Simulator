
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from algorithms.bfs import bfs
from algorithms.dfs import dfs
from algorithms.ucs import ucs
from algorithms.dls import dls
from algorithms.ids import ids
from algorithms.greedy import greedy
from algorithms.astar import astar
from fuzzy_logic.fuzzy_decision import run_fuzzy_system

st.set_page_config(
    page_title="AI Problem Solving Simulator",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI PROBLEM SOLVING SIMULATOR")
st.caption("Intelligent Search Algorithms | Performance Analysis | Fuzzy Logic")

# Sample graph
simple_graph = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F", "G"],
    "D": [],
    "E": ["H"],
    "F": [],
    "G": ["H"],
    "H": []
}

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

# Sidebar
st.sidebar.title("🧭 Navigation")

page = st.sidebar.radio(
    "Select Module",
    [
        "Home",
        "Search Algorithms",
        "Performance Analysis",
        "Fuzzy Logic",
        "Algorithm Comparison"
    ]
)

# HOME
if page == "Home":

    st.header("Welcome to AI Problem Solving Simulator")

    st.write(
        "This application demonstrates different Artificial "
        "Intelligence problem-solving techniques."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Search Algorithms", "7")
    col2.metric("AI Modules", "2")
    col3.metric("Project Type", "AI Simulator")

    st.subheader("Available Algorithms")

    algorithms = [
        "Breadth First Search (BFS)",
        "Depth First Search (DFS)",
        "Uniform Cost Search (UCS)",
        "Depth Limited Search (DLS)",
        "Iterative Deepening Search (IDS)",
        "Greedy Best First Search",
        "A* Search"
    ]

    for algorithm in algorithms:
        st.write("✅ " + algorithm)

    st.info("Select a module from the sidebar to get started.")

# SEARCH ALGORITHMS
elif page == "Search Algorithms":

    st.header("🔍 Search Algorithms")

    algorithm = st.selectbox(
        "Choose Algorithm",
        [
            "BFS",
            "DFS",
            "UCS",
            "DLS",
            "IDS",
            "Greedy",
            "A*"
        ]
    )

    col1, col2 = st.columns(2)

    with col1:
        start = st.selectbox("Start Node", list(simple_graph.keys()))

    with col2:
        goal = st.selectbox(
            "Goal Node",
            list(simple_graph.keys()),
            index=7
        )

    depth_limit = 5

    if algorithm in ["DLS", "IDS"]:
        depth_limit = st.slider(
            "Maximum Depth",
            min_value=0,
            max_value=10,
            value=5
        )

    if st.button("🚀 Run Algorithm", type="primary"):

        try:
            if algorithm == "BFS":
                result = bfs(simple_graph, start, goal)

            elif algorithm == "DFS":
                result = dfs(simple_graph, start, goal)

            elif algorithm == "UCS":
                result = ucs(weighted_graph, start, goal)

            elif algorithm == "DLS":
                result = dls(
                    simple_graph, start, goal, depth_limit
                )

            elif algorithm == "IDS":
                result = ids(
                    simple_graph, start, goal, depth_limit
                )

            elif algorithm == "Greedy":
                result = greedy(
                    simple_graph,
                    heuristic,
                    start,
                    goal
                )

            else:
                result = astar(
                    weighted_graph,
                    heuristic,
                    start,
                    goal
                )

            st.subheader("Algorithm Results")

            if result["path"] is not None:
                st.success("Goal Found!")

                st.write("**Solution Path:**")
                st.code(" → ".join(result["path"]))

                col1, col2 = st.columns(2)
                col1.metric("Path Cost", result["path_cost"])
                col2.metric("Nodes Explored", result["nodes_explored"])

            else:
                st.warning("No solution found.")

            col1, col2 = st.columns(2)

            col1.metric(
                "Execution Time",
                f'{result["execution_time"] * 1000:.4f} ms'
            )

            col2.metric(
                "Memory Usage",
                f'{result["memory_bytes"] / 1024:.4f} KB'
            )

            st.json(result)

        except Exception as e:
            st.error(f"Error: {e}")

# PERFORMANCE ANALYSIS
elif page == "Performance Analysis":

    st.header("📊 Performance Analysis")

    file_path = "results/performance_results.csv"

    try:
        df = pd.read_csv(file_path)

        st.subheader("Performance Results")
        st.dataframe(df, use_container_width=True)

        st.subheader("Execution Time Comparison")

        if "Execution Time (ms)" in df.columns:
            fig, ax = plt.subplots()
            ax.bar(
                df["Algorithm"],
                df["Execution Time (ms)"]
            )
            ax.set_ylabel("Time (ms)")
            ax.set_xlabel("Algorithm")
            ax.tick_params(axis="x", rotation=30)
            st.pyplot(fig)
            plt.close(fig)

        st.subheader("Nodes Explored Comparison")

        if "Nodes Explored" in df.columns:
            fig, ax = plt.subplots()
            ax.bar(
                df["Algorithm"],
                df["Nodes Explored"]
            )
            ax.set_ylabel("Nodes")
            ax.set_xlabel("Algorithm")
            ax.tick_params(axis="x", rotation=30)
            st.pyplot(fig)
            plt.close(fig)

        st.subheader("Memory Comparison")

        if "Memory (KB)" in df.columns:
            fig, ax = plt.subplots()
            ax.bar(
                df["Algorithm"],
                df["Memory (KB)"]
            )
            ax.set_ylabel("Memory (KB)")
            ax.set_xlabel("Algorithm")
            ax.tick_params(axis="x", rotation=30)
            st.pyplot(fig)
            plt.close(fig)

    except FileNotFoundError:
        st.warning("Performance CSV file not found in results folder.")

# FUZZY LOGIC
elif page == "Fuzzy Logic":

    st.header("🌡️ Fuzzy Logic Decision System")

    temperature = st.slider(
        "Select Temperature (°C)",
        min_value=0,
        max_value=40,
        value=25
    )

    st.write(f"Selected Temperature: **{temperature} °C**")

    if st.button("Calculate Fan Speed", type="primary"):

        try:
            # Calculate without opening desktop matplotlib windows
            import matplotlib
            matplotlib.use("Agg")

            from fuzzy_logic.fuzzy_decision import (
                run_fuzzy_system
            )

            import skfuzzy as fuzz
            import numpy as np
            from skfuzzy import control as ctrl

            temp = ctrl.Antecedent(
                np.arange(0, 41, 1), "temperature"
            )

            fan = ctrl.Consequent(
                np.arange(0, 101, 1), "fan_speed"
            )

            temp["low"] = fuzz.trimf(
                temp.universe, [0, 0, 20]
            )
            temp["medium"] = fuzz.trimf(
                temp.universe, [10, 20, 30]
            )
            temp["high"] = fuzz.trimf(
                temp.universe, [20, 40, 40]
            )

            fan["slow"] = fuzz.trimf(
                fan.universe, [0, 0, 50]
            )
            fan["normal"] = fuzz.trimf(
                fan.universe, [25, 50, 75]
            )
            fan["fast"] = fuzz.trimf(
                fan.universe, [50, 100, 100]
            )

            rules = [
                ctrl.Rule(temp["low"], fan["slow"]),
                ctrl.Rule(temp["medium"], fan["normal"]),
                ctrl.Rule(temp["high"], fan["fast"])
            ]

            system = ctrl.ControlSystem(rules)
            simulation = ctrl.ControlSystemSimulation(system)
            simulation.input["temperature"] = temperature
            simulation.compute()

            speed = simulation.output["fan_speed"]

            st.subheader("Fuzzy Logic Result")

            col1, col2 = st.columns(2)

            col1.metric("Temperature", f"{temperature} °C")
            col2.metric("Recommended Fan Speed", f"{speed:.2f}%")

            if speed < 35:
                st.success("Decision: Slow Fan Speed")
            elif speed < 65:
                st.info("Decision: Normal Fan Speed")
            else:
                st.warning("Decision: Fast Fan Speed")

            st.progress(int(speed))

        except Exception as e:
            st.error(f"Fuzzy Logic Error: {e}")

# ALGORITHM COMPARISON
elif page == "Algorithm Comparison":

    st.header("⚖️ Algorithm Comparison")

    if st.button("Compare All Algorithms", type="primary"):

        results = []

        try:
            results.append(bfs(simple_graph, "A", "H"))
            results.append(dfs(simple_graph, "A", "H"))
            results.append(ucs(weighted_graph, "A", "H"))
            results.append(dls(simple_graph, "A", "H", 5))
            results.append(ids(simple_graph, "A", "H", 5))
            results.append(
                greedy(simple_graph, heuristic, "A", "H")
            )
            results.append(
                astar(weighted_graph, heuristic, "A", "H")
            )

            df = pd.DataFrame(results)

            df["execution_time_ms"] = (
                df["execution_time"] * 1000
            )

            df["memory_kb"] = (
                df["memory_bytes"] / 1024
            )

            st.subheader("Comparison Table")

            display_df = df[
                [
                    "algorithm",
                    "path",
                    "path_cost",
                    "nodes_explored",
                    "execution_time_ms",
                    "memory_kb"
                ]
            ]

            st.dataframe(
                display_df,
                use_container_width=True
            )

            st.subheader("Execution Time")

            fig, ax = plt.subplots()

            ax.bar(
                df["algorithm"],
                df["execution_time_ms"]
            )

            ax.set_ylabel("Milliseconds")
            ax.tick_params(axis="x", rotation=30)

            st.pyplot(fig)
            plt.close(fig)

            st.subheader("Nodes Explored")

            fig, ax = plt.subplots()

            ax.bar(
                df["algorithm"],
                df["nodes_explored"]
            )

            ax.set_ylabel("Nodes")
            ax.tick_params(axis="x", rotation=30)

            st.pyplot(fig)
            plt.close(fig)

            st.success("Comparison completed successfully!")

        except Exception as e:
            st.error(f"Comparison Error: {e}")

st.sidebar.markdown("---")
st.sidebar.caption("AI Problem Solving Simulator | Project")
