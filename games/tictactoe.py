
import math
import time


EMPTY = " "
HUMAN = "X"
AI = "O"


def print_board(board):
    print()
    for i in range(0, 9, 3):
        print(" | ".join(board[i:i + 3]))
        if i < 6:
            print("--+---+--")
    print()


def winner(board):
    wins = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b, c in wins:
        if board[a] == board[b] == board[c] != EMPTY:
            return board[a]

    return None


def available_moves(board):
    return [i for i in range(9) if board[i] == EMPTY]


def minimax(board, depth, maximizing):
    result = winner(board)

    if result == AI:
        return 10 - depth

    if result == HUMAN:
        return depth - 10

    if not available_moves(board):
        return 0

    if maximizing:
        best = -math.inf

        for move in available_moves(board):
            board[move] = AI
            score = minimax(board, depth + 1, False)
            board[move] = EMPTY
            best = max(best, score)

        return best

    best = math.inf

    for move in available_moves(board):
        board[move] = HUMAN
        score = minimax(board, depth + 1, True)
        board[move] = EMPTY
        best = min(best, score)

    return best


def alpha_beta(board, depth, alpha, beta, maximizing):
    result = winner(board)

    if result == AI:
        return 10 - depth

    if result == HUMAN:
        return depth - 10

    if not available_moves(board):
        return 0

    if maximizing:
        best = -math.inf

        for move in available_moves(board):
            board[move] = AI
            score = alpha_beta(
                board, depth + 1, alpha, beta, False
            )
            board[move] = EMPTY

            best = max(best, score)
            alpha = max(alpha, best)

            if beta <= alpha:
                break

        return best

    best = math.inf

    for move in available_moves(board):
        board[move] = HUMAN
        score = alpha_beta(
            board, depth + 1, alpha, beta, True
        )
        board[move] = EMPTY

        best = min(best, score)
        beta = min(beta, best)

        if beta <= alpha:
            break

    return best


def get_best_move(board, algorithm):
    best_score = -math.inf
    best_move = None

    start = time.perf_counter()

    for move in available_moves(board):
        board[move] = AI

        if algorithm == "minimax":
            score = minimax(board, 0, False)
        else:
            score = alpha_beta(
                board, 0, -math.inf, math.inf, False
            )

        board[move] = EMPTY

        if score > best_score:
            best_score = score
            best_move = move

    elapsed = time.perf_counter() - start

    return best_move, elapsed


def play_game():
    board = [EMPTY] * 9

    print("TIC TAC TOE")
    print("You are X, AI is O")
    print("Choose AI algorithm:")
    print("1. Minimax")
    print("2. Alpha-Beta Pruning")

    choice = input("Enter choice: ").strip()
    algorithm = "minimax" if choice == "1" else "alpha"

    while True:
        print_board(board)

        try:
            move = int(input("Enter position (1-9): ")) - 1
        except ValueError:
            print("Enter a number from 1 to 9.")
            continue

        if move not in range(9) or board[move] != EMPTY:
            print("Invalid move. Try again.")
            continue

        board[move] = HUMAN

        if winner(board):
            print_board(board)
            print("Human Wins!")
            break

        if not available_moves(board):
            print_board(board)
            print("Draw!")
            break

        ai_move, elapsed = get_best_move(board, algorithm)
        board[ai_move] = AI

        print("AI selected position:", ai_move + 1)
        print("AI thinking time:", elapsed)

        if winner(board):
            print_board(board)
            print("AI Wins!")
            break

        if not available_moves(board):
            print_board(board)
            print("Draw!")
            break


if __name__ == "__main__":
    play_game()
