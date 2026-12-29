
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch

from algorithms.bfs import bfs
from algorithms.dfs import dfs
from algorithms.ucs import ucs
from algorithms.dls import dls
from algorithms.ids import ids
from algorithms.greedy import greedy
from algorithms.astar import astar


# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="Emerald AI | Problem Solving Simulator",
    page_icon="🌿",
    layout="wide"
)


# --------------------------------------------------
# EMERALD TECH THEME
# --------------------------------------------------

st.markdown("""
<style>
.stApp {
    background: #10231F;
    color: #F0FFF8;
}

[data-testid="stSidebar"] {
    background: #0B1B17;
    border-right: 1px solid #285044;
}

[data-testid="stSidebar"] * {
    color: #F0FFF8 !important;
}

h1, h2, h3 {
    color: #42C99A !important;
}

p, label, span {
    color: #E0F2E9;
}

div[data-testid="stMetric"] {
    background: #1B3730;
    border: 1px solid #326453;
    padding: 18px;
    border-radius: 14px;
}

div[data-testid="stMetricValue"] {
    color: #42C99A;
}

.stButton > button {
    background: #42C99A;
    color: #10231F;
    border: none;
    border-radius: 10px;
    font-weight: bold;
    min-height: 42px;
}

.stButton > button:hover {
    background: #E8BD62;
    color: #10231F;
}

div[data-baseweb="select"] > div {
    background: #1B3730;
    border-color: #42C99A;
}

.stProgress > div > div {
    background: #42C99A;
}

hr {
    border-color: #326453;
}

.emerald-card {
    background: #1B3730;
    border: 1px solid #326453;
    padding: 20px;
    border-radius: 15px;
    margin-bottom: 12px;
}

.hero {
    background: linear-gradient(120deg, #1B3730, #10231F);
    border: 1px solid #42C99A;
    border-radius: 18px;
    padding: 30px;
    margin-bottom: 22px;
}

.hero h1 {
    color: #42C99A;
    font-size: 34px;
}

.small-muted {
    color: #A7C7B8;
    font-size: 14px;
}
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# MAZE CONFIGURATION
# --------------------------------------------------

ROWS = 7
COLS = 7

START = (0, 0)
GOAL = (6, 6)

WALLS = {
    (1, 1), (1, 2), (1, 4),
    (2, 4), (3, 1), (3, 2),
    (3, 4), (4, 4), (5, 2),
    (5, 4)
}

MUD = {
    (0, 3), (2, 1), (4, 3), (5, 5)
}


def node_name(position):
    return f"{position[0]}-{position[1]}"


def build_maze_graph():

    simple_graph = {}
    weighted_graph = {}
    heuristic = {}

    for r in range(ROWS):
        for c in range(COLS):

            position = (r, c)

            if position in WALLS:
                continue

            node = node_name(position)

            simple_graph[node] = []
            weighted_graph[node] = []

            heuristic[node] = (
                abs(GOAL[0] - r) +
                abs(GOAL[1] - c)
            )

            directions = [
                (-1, 0),
                (1, 0),
                (0, -1),
                (0, 1)
            ]

            for dr, dc in directions:

                nr = r + dr
                nc = c + dc

                neighbor_position = (nr, nc)

                if (
                    0 <= nr < ROWS
                    and 0 <= nc < COLS
                    and neighbor_position not in WALLS
                ):

                    neighbor = node_name(neighbor_position)

                    simple_graph[node].append(neighbor)

                    cost = 4 if neighbor_position in MUD else 1

                    weighted_graph[node].append(
                        (neighbor, cost)
                    )

    return simple_graph, weighted_graph, heuristic


simple_graph, weighted_graph, heuristic = build_maze_graph()


# --------------------------------------------------
# ALGORITHM RUNNER
# --------------------------------------------------

def run_selected_algorithm(
    algorithm,
    start_position,
    goal_position,
    depth_limit=10
):

    start = node_name(start_position)
    goal = node_name(goal_position)

    if algorithm == "BFS":
        return bfs(simple_graph, start, goal)

    elif algorithm == "DFS":
        return dfs(simple_graph, start, goal)

    elif algorithm == "UCS":
        return ucs(weighted_graph, start, goal)

    elif algorithm == "DLS":
        return dls(simple_graph, start, goal, depth_limit)

    elif algorithm == "IDS":
        return ids(simple_graph, start, goal, depth_limit)

    elif algorithm == "Greedy":
        return greedy(
            simple_graph,
            heuristic,
            start,
            goal
        )

    elif algorithm == "A*":
        return astar(
            weighted_graph,
            heuristic,
            start,
            goal
        )


# --------------------------------------------------
# MAZE DISPLAY - FIXED VERSION
# --------------------------------------------------

def show_maze(path=None, player=None):

    maze = np.zeros((ROWS, COLS), dtype=int)

    # Walls
    for r, c in WALLS:
        maze[r, c] = 1

    # Mud
    for r, c in MUD:
        maze[r, c] = 2

    # AI Path
    if path:
        for node in path:
            try:
                r, c = map(int, node.split("-"))

                if (r, c) not in WALLS:
                    maze[r, c] = 3

            except (ValueError, AttributeError):
                continue

    # Start and Goal
    maze[START] = 4
    maze[GOAL] = 5

    # Player
    if player is not None:
        maze[player] = 6

    colors = [
        "#1B3730",  # Empty
        "#07120F",  # Wall
        "#A77B35",  # Mud
        "#E8BD62",  # AI Path
        "#42C99A",  # Start
        "#F5C542",  # Goal
        "#FFFFFF"   # Player
    ]

    cmap = ListedColormap(colors)

    fig, ax = plt.subplots(figsize=(6.5, 6.5))

    fig.patch.set_facecolor("#10231F")
    ax.set_facecolor("#10231F")

    ax.imshow(
        maze,
        cmap=cmap,
        vmin=0,
        vmax=6,
        interpolation="nearest"
    )

    # Grid
    ax.set_xticks(np.arange(-0.5, COLS, 1), minor=True)
    ax.set_yticks(np.arange(-0.5, ROWS, 1), minor=True)

    ax.grid(
        which="minor",
        color="#42C99A",
        linewidth=2
    )

    ax.tick_params(
        which="both",
        bottom=False,
        left=False,
        labelbottom=False,
        labelleft=False
    )

    # Cell labels
    path_positions = set()

    if path:
        for node in path:
            try:
                path_positions.add(
                    tuple(map(int, node.split("-")))
                )
            except (ValueError, AttributeError):
                pass

    for r in range(ROWS):
        for c in range(COLS):

            position = (r, c)

            if position == START:
                label = "S"
            elif position == GOAL:
                label = "G"
            elif position == player:
                label = "P"
            elif position in WALLS:
                label = ""
            elif position in path_positions:
                label = "●"
            elif position in MUD:
                label = "◆"
            else:
                label = ""

            ax.text(
                c,
                r,
                label,
                ha="center",
                va="center",
                fontsize=17,
                fontweight="bold",
                color=(
                    "#10231F"
                    if label in ["S", "G", "P"]
                    else "#F0FFF8"
                )
            )

    # Legend
    legend_items = [
        Patch(facecolor="#42C99A", label="Start"),
        Patch(facecolor="#F5C542", label="Goal"),
        Patch(facecolor="#07120F", label="Wall"),
        Patch(facecolor="#A77B35", label="Mud"),
        Patch(facecolor="#E8BD62", label="AI Path"),
        Patch(facecolor="#FFFFFF", label="Player")
    ]

    ax.legend(
        handles=legend_items,
        loc="upper center",
        bbox_to_anchor=(0.5, -0.06),
        ncol=3,
        frameon=False,
        labelcolor="#F0FFF8",
        fontsize=9
    )

    ax.set_title(
        "EMERALD AI - MAZE BOARD",
        color="#42C99A",
        fontsize=16,
        fontweight="bold",
        pad=18
    )

    plt.tight_layout()

    st.pyplot(fig, use_container_width=True)

    plt.close(fig)


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "player_position" not in st.session_state:
    st.session_state.player_position = START

if "maze_result" not in st.session_state:
    st.session_state.maze_result = None

if "maze_path" not in st.session_state:
    st.session_state.maze_path = None

if "player_won" not in st.session_state:
    st.session_state.player_won = False


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.markdown(
    "<h1 style='color:#42C99A;'>🌿 EMERALD AI</h1>",
    unsafe_allow_html=True
)

st.sidebar.caption("Intelligent Problem Solving Simulator")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Home",
        "Algorithm Games",
        "Performance Analysis",
        "Fuzzy Logic",
        "Algorithm Comparison"
    ]
)

st.sidebar.markdown("---")
st.sidebar.markdown("**AI Search Algorithms**")

for name in ["BFS", "DFS", "UCS", "DLS", "IDS", "Greedy", "A*"]:
    st.sidebar.write("🟢 " + name)

st.sidebar.markdown("---")
st.sidebar.caption("Emerald Tech Edition")


# --------------------------------------------------
# HOME
# --------------------------------------------------

if page == "Home":

    st.markdown("""
    <div class="hero">
        <h1>🌿 AI PROBLEM SOLVING SIMULATOR</h1>
        <p style="font-size:17px;">
        Explore intelligent search algorithms, solve interactive
        mazes and understand how Artificial Intelligence makes decisions.
        </p>
        <p style="color:#E8BD62;">
        LEARN • EXPLORE • SOLVE • COMPARE
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    col1.metric("Search Algorithms", "7")
    col2.metric("Interactive Maze", "1")
    col3.metric("AI Decision System", "Fuzzy Logic")

    st.subheader("Explore Your AI Modules")

    cards = [
        ("🔍 Search Algorithms", "BFS, DFS, UCS, DLS, IDS, Greedy and A*"),
        ("🎮 Algorithm Games", "Play and solve an interactive maze"),
        ("📊 Performance Analysis", "Compare time, memory and explored nodes"),
        ("🌡️ Fuzzy Logic", "Explore an intelligent fan-speed decision system"),
        ("⚖️ Algorithm Comparison", "Run all seven algorithms together")
    ]

    for title, description in cards:
        st.markdown(
            f"""
            <div class="emerald-card">
                <h3>{title}</h3>
                <p>{description}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.info("Choose a module from the sidebar to begin.")


# --------------------------------------------------
# ALGORITHM GAMES
# --------------------------------------------------

elif page == "Algorithm Games":

    st.title("🎮 AI Algorithm Games")
    st.caption("Challenge the maze with seven intelligent search algorithms.")

    algorithm = st.selectbox(
        "Select AI Algorithm",
        ["BFS", "DFS", "UCS", "DLS", "IDS", "Greedy", "A*"]
    )

    descriptions = {
        "BFS": "Explores nodes level by level.",
        "DFS": "Explores one branch deeply before backtracking.",
        "UCS": "Finds the lowest total-cost route.",
        "DLS": "Searches only within a specified depth.",
        "IDS": "Repeatedly increases the search depth.",
        "Greedy": "Chooses nodes using the heuristic.",
        "A*": "Combines path cost and heuristic."
    }

    st.markdown(
        f"""
        <div class="emerald-card">
            <h3>{algorithm} Maze Challenge</h3>
            <p>{descriptions[algorithm]}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("### 🗺️ Maze Board")

    show_maze(
        path=st.session_state.maze_path,
        player=st.session_state.player_position
    )

    st.markdown("### 🎯 Challenge")

    st.write("Start: Top-left corner")
    st.write("Goal: Bottom-right corner")

    depth_limit = 10

    if algorithm in ["DLS", "IDS"]:
        depth_limit = st.slider(
            "Search Depth Limit",
            1,
            30,
            10
        )

    col1, col2 = st.columns(2)

    with col1:
        if st.button(
            "🚀 Run AI Solver",
            type="primary",
            use_container_width=True
        ):

            try:
                result = run_selected_algorithm(
                    algorithm,
                    START,
                    GOAL,
                    depth_limit
                )

                st.session_state.maze_result = result
                st.session_state.maze_path = result["path"]

                st.rerun()

            except Exception as e:
                st.error(f"Algorithm Error: {e}")

    with col2:
        if st.button(
            "🔄 Reset Maze",
            use_container_width=True
        ):

            st.session_state.maze_result = None
            st.session_state.maze_path = None
            st.session_state.player_position = START
            st.session_state.player_won = False

            st.rerun()

    # RESULTS
    if st.session_state.maze_result is not None:

        result = st.session_state.maze_result

        st.markdown("---")
        st.subheader("🏆 AI Solution Results")

        if result["path"] is not None:

            st.success("Goal Found Successfully!")

            st.write("**Solution Path:**")
            st.code(" → ".join(result["path"]))

            col1, col2, col3 = st.columns(3)

            col1.metric("Path Cost", result["path_cost"])

            col2.metric("Nodes Explored", result["nodes_explored"])

            col3.metric(
                "Execution Time",
                f'{result["execution_time"] * 1000:.4f} ms'
            )

            st.metric(
                "Memory Usage",
                f'{result["memory_bytes"] / 1024:.4f} KB'
            )

            st.markdown("### 🟡 AI Found Path")

            show_maze(path=result["path"])

        else:

            st.warning("No path found. Try another algorithm or depth limit.")

            st.metric(
                "Nodes Explored",
                result["nodes_explored"]
            )

    # MANUAL PLAYER MODE
    st.markdown("---")
    st.subheader("🧍 Manual Player Mode")

    st.write(
        "Try solving the maze yourself. Use the movement buttons "
        "to reach the goal."
    )

    player = st.session_state.player_position

    st.write(f"Current Position: **{player}**")

    move1, move2, move3 = st.columns(3)

    def move_player(dr, dc):

        current = st.session_state.player_position

        new_position = (
            current[0] + dr,
            current[1] + dc
        )

        if (
            0 <= new_position[0] < ROWS
            and 0 <= new_position[1] < COLS
            and new_position not in WALLS
        ):

            st.session_state.player_position = new_position

            if new_position == GOAL:
                st.session_state.player_won = True

        else:
            st.warning("You cannot move through a wall or outside the maze.")

    with move2:
        if st.button("⬆️ Up", use_container_width=True):
            move_player(-1, 0)
            st.rerun()

    with move1:
        if st.button("⬅️ Left", use_container_width=True):
            move_player(0, -1)
            st.rerun()

    with move3:
        if st.button("➡️ Right", use_container_width=True):
            move_player(0, 1)
            st.rerun()

    center1, center2, center3 = st.columns(3)

    with center2:
        if st.button("⬇️ Down", use_container_width=True):
            move_player(1, 0)
            st.rerun()

    show_maze(player=st.session_state.player_position)

    if st.session_state.player_position == GOAL:
        st.balloons()
        st.success("Congratulations! You solved the maze!")


# --------------------------------------------------
# PERFORMANCE ANALYSIS
# --------------------------------------------------

elif page == "Performance Analysis":

    st.title("📊 Performance Analysis")
    st.caption("Analyze the performance of your AI search algorithms.")

    file_path = "results/performance_results.csv"

    try:

        df = pd.read_csv(file_path)

        st.subheader("Performance Results")
        st.dataframe(df, use_container_width=True)

        chart_columns = [
            ("Execution Time (ms)", "Execution Time"),
            ("Nodes Explored", "Nodes Explored"),
            ("Memory (KB)", "Memory Usage")
        ]

        for column, heading in chart_columns:

            if column in df.columns:

                st.subheader(heading)

                fig, ax = plt.subplots(figsize=(9, 4))

                ax.set_facecolor("#1B3730")
                fig.patch.set_facecolor("#10231F")

                ax.bar(
                    df["Algorithm"],
                    df[column],
                    color="#42C99A"
                )

                ax.set_ylabel(column, color="#F0FFF8")
                ax.tick_params(
                    axis="x",
                    rotation=30,
                    colors="#F0FFF8"
                )
                ax.tick_params(axis="y", colors="#F0FFF8")

                for spine in ax.spines.values():
                    spine.set_color("#326453")

                st.pyplot(fig, use_container_width=True)
                plt.close(fig)

    except FileNotFoundError:
        st.warning("Performance CSV file not found in results folder.")

    except Exception as e:
        st.error(f"Performance Analysis Error: {e}")


# --------------------------------------------------
# FUZZY LOGIC
# --------------------------------------------------

elif page == "Fuzzy Logic":

    st.title("🌡️ Fuzzy Logic Decision System")

    st.write(
        "Adjust the temperature and calculate the recommended fan speed."
    )

    temperature = st.slider(
        "Temperature (°C)",
        0,
        40,
        25
    )

    st.metric("Selected Temperature", f"{temperature} °C")

    if st.button("Calculate Fan Speed", type="primary"):

        try:

            import skfuzzy as fuzz
            from skfuzzy import control as ctrl

            temp = ctrl.Antecedent(
                np.arange(0, 41, 1),
                "temperature"
            )

            fan = ctrl.Consequent(
                np.arange(0, 101, 1),
                "fan_speed"
            )

            temp["low"] = fuzz.trimf(
                temp.universe,
                [0, 0, 20]
            )

            temp["medium"] = fuzz.trimf(
                temp.universe,
                [10, 20, 30]
            )

            temp["high"] = fuzz.trimf(
                temp.universe,
                [20, 40, 40]
            )

            fan["slow"] = fuzz.trimf(
                fan.universe,
                [0, 0, 50]
            )

            fan["normal"] = fuzz.trimf(
                fan.universe,
                [25, 50, 75]
            )

            fan["fast"] = fuzz.trimf(
                fan.universe,
                [50, 100, 100]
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

            st.subheader("Decision Result")

            col1, col2 = st.columns(2)

            col1.metric("Temperature", f"{temperature} °C")
            col2.metric("Fan Speed", f"{speed:.2f}%")

            st.progress(max(0, min(100, int(speed))))

            if speed < 35:
                st.success("Decision: Slow Fan Speed")
            elif speed < 65:
                st.info("Decision: Normal Fan Speed")
            else:
                st.warning("Decision: Fast Fan Speed")

        except Exception as e:
            st.error(f"Fuzzy Logic Error: {e}")


# --------------------------------------------------
# ALGORITHM COMPARISON
# --------------------------------------------------

elif page == "Algorithm Comparison":

    st.title("⚖️ Algorithm Comparison")

    st.write(
        "Run all seven search algorithms on the same maze "
        "and compare their performance."
    )

    if st.button("Compare All Algorithms", type="primary"):

        results = []

        try:

            results.append(
                bfs(simple_graph, node_name(START), node_name(GOAL))
            )

            results.append(
                dfs(simple_graph, node_name(START), node_name(GOAL))
            )

            results.append(
                ucs(weighted_graph, node_name(START), node_name(GOAL))
            )

            results.append(
                dls(simple_graph, node_name(START), node_name(GOAL), 30)
            )

            results.append(
                ids(simple_graph, node_name(START), node_name(GOAL), 30)
            )

            results.append(
                greedy(
                    simple_graph,
                    heuristic,
                    node_name(START),
                    node_name(GOAL)
                )
            )

            results.append(
                astar(
                    weighted_graph,
                    heuristic,
                    node_name(START),
                    node_name(GOAL)
                )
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

            for column, heading in [
                ("execution_time_ms", "Execution Time"),
                ("nodes_explored", "Nodes Explored"),
                ("memory_kb", "Memory Usage")
            ]:

                st.subheader(heading)

                fig, ax = plt.subplots(figsize=(9, 4))

                ax.set_facecolor("#1B3730")
                fig.patch.set_facecolor("#10231F")

                ax.bar(
                    df["algorithm"],
                    df[column],
                    color="#42C99A"
                )

                ax.tick_params(
                    axis="x",
                    rotation=30,
                    colors="#F0FFF8"
                )

                ax.tick_params(
                    axis="y",
                    colors="#F0FFF8"
                )

                for spine in ax.spines.values():
                    spine.set_color("#326453")

                st.pyplot(fig, use_container_width=True)
                plt.close(fig)

            st.success("All algorithms compared successfully!")

        except Exception as e:
            st.error(f"Comparison Error: {e}")


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.sidebar.markdown("---")

st.sidebar.markdown(
    """
    <p style='text-align:center;color:#42C99A;'>
    🌿 EMERALD TECH EDITION<br>
    AI Problem Solving Simulator
    </p>
    """,
    unsafe_allow_html=True
)
