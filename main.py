from collections import deque
import os

print(os.getcwd())

# Global counters
backtrack_calls = 0
failures = 0


# Read board from file
def read_board(filename):
    board = []
    with open(filename, 'r') as f:
        for line in f:
            board.append([int(x) for x in line.strip()])
    return board


# prijnt board
def print_board(board):
    for row in board:
        print(" ".join(str(x) for x in row))


# for get neighbors
def get_neighbors(row, col):
    neighbors = set()

    for i in range(9):
        neighbors.add((row, i))
        neighbors.add((i, col))

    start_row = (row // 3) * 3
    start_col = (col // 3) * 3

    for i in range(3):
        for j in range(3):
            neighbors.add((start_row + i, start_col + j))

    neighbors.remove((row, col))
    return neighbors


# Initialize domains
def initialize_domains(board):
    domains = {}

    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                domains[(r, c)] = set(range(1, 10))
            else:
                domains[(r, c)] = {board[r][c]}

    return domains


# AC3
def AC3(domains):
    queue = deque()

    for cell in domains:
        for neighbor in get_neighbors(*cell):
            queue.append((cell, neighbor))

    while queue:
        xi, xj = queue.popleft()

        if revise(domains, xi, xj):
            if len(domains[xi]) == 0:
                return False

            for neighbor in get_neighbors(*xi):
                if neighbor != xj:
                    queue.append((neighbor, xi))

    return True


# Revise
def revise(domains, xi, xj):
    revised = False

    for x in set(domains[xi]):
        if all(x == y for y in domains[xj]):
            domains[xi].remove(x)
            revised = True

    return revised


# Check consistency
def is_consistent(board, row, col, num):

    for i in range(9):
        if board[row][i] == num:
            return False

    for i in range(9):
        if board[i][col] == num:
            return False

    start_row = (row // 3) * 3
    start_col = (col // 3) * 3

    for i in range(3):
        for j in range(3):
            if board[start_row + i][start_col + j] == num:
                return False

    return True


# Backtracking
def backtrack(board, domains):
    global backtrack_calls, failures
    backtrack_calls += 1

    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:

                for num in sorted(domains[(r, c)]):

                    if is_consistent(board, r, c, num):

                        # Assign
                        board[r][c] = num
                        saved_domains = {k: set(v) for k, v in domains.items()}
                        domains[(r, c)] = {num}

                        # Forward Checking
                        for neighbor in get_neighbors(r, c):
                            domains[neighbor].discard(num)

                        # AC-3
                        if AC3(domains):
                            if backtrack(board, domains):
                                return True

                        # Backtrack
                        board[r][c] = 0
                        domains = saved_domains

                #  Count failure when no value works
                failures += 1
                return False

    return True


# main
if __name__ == "__main__":

    files = ["easy.txt", "medium.txt", "hard.txt", "veryHard.txt"]

    for file in files:

        print("\n==============================")
        print("Solving:", file)

        # Reset counters
        backtrack_calls = 0
        failures = 0

        board = read_board(file)

        print("\nInput Sudoku:")
        print_board(board)

        domains = initialize_domains(board)

        AC3(domains)

        if backtrack(board, domains):
            print("\nSolved Sudoku:")
            print_board(board)
        else:
            print("No solution found.")

        # Print stats
        print("\nBacktrack Calls:", backtrack_calls)
        print("Failures:", failures)