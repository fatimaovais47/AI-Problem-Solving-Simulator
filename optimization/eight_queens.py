
import random
import time
import tracemalloc


N = 8


def conflicts(board):
    count = 0

    for i in range(N):
        for j in range(i + 1, N):
            if board[i] == board[j]:
                count += 1
            elif abs(board[i] - board[j]) == abs(i - j):
                count += 1

    return count


def show_board(board):
    for row in range(N):
        line = ""

        for col in range(N):
            if board[col] == row:
                line += " Q "
            else:
                line += " . "

        print(line)


def hill_climbing():
    start_time = time.perf_counter()
    tracemalloc.start()

    board = [random.randint(0, 7) for _ in range(N)]
    explored = 0

    while True:
        current_score = conflicts(board)
        explored += 1

        if current_score == 0:
            break

        best_board = board[:]
        best_score = current_score

        for col in range(N):
            for row in range(N):
                candidate = board[:]
                candidate[col] = row

                score = conflicts(candidate)
                explored += 1

                if score < best_score:
                    best_score = score
                    best_board = candidate

        if best_score >= current_score:
            board = [random.randint(0, 7) for _ in range(N)]
        else:
            board = best_board

    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return {
        "algorithm": "Hill Climbing",
        "board": board,
        "conflicts": conflicts(board),
        "nodes_explored": explored,
        "execution_time": time.perf_counter() - start_time,
        "memory_bytes": peak
    }


def genetic_algorithm(population_size=100, generations=1000):
    start_time = time.perf_counter()
    tracemalloc.start()

    population = [
        [random.randint(0, 7) for _ in range(N)]
        for _ in range(population_size)
    ]

    explored = 0

    for generation in range(generations):
        population.sort(key=conflicts)
        explored += len(population)

        best = population[0]

        if conflicts(best) == 0:
            break

        new_population = [best[:]]

        while len(new_population) < population_size:
            parent1 = random.choice(population[:20])
            parent2 = random.choice(population[:20])

            point = random.randint(1, N - 1)

            child = parent1[:point] + parent2[point:]

            if random.random() < 0.2:
                index = random.randint(0, N - 1)
                child[index] = random.randint(0, 7)

            new_population.append(child)

        population = new_population

    best = min(population, key=conflicts)

    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return {
        "algorithm": "Genetic Algorithm",
        "board": best,
        "conflicts": conflicts(best),
        "generations": generation + 1,
        "nodes_explored": explored,
        "execution_time": time.perf_counter() - start_time,
        "memory_bytes": peak
    }


if __name__ == "__main__":

    random.seed(42)

    print("========== HILL CLIMBING ==========")

    result1 = hill_climbing()
    print(result1)
    show_board(result1["board"])

    print("\n========== GENETIC ALGORITHM ==========")

    result2 = genetic_algorithm()
    print(result2)
    show_board(result2["board"])
