# N-Queen Problem
N = int(input("Enter number of queens: "))


# Function to print board
def print_board(board):

    for i in range(N):

        for j in range(N):

            print(board[i][j], end=" ")

        print()


# Function to check safe position
def is_safe(board, row, col):

    # Check left side
    for i in range(col):

        if board[row][i] == 1:
            return False

    # Check upper diagonal
    i = row
    j = col

    while i >= 0 and j >= 0:

        if board[i][j] == 1:
            return False

        i -= 1
        j -= 1

    # Check lower diagonal
    i = row
    j = col

    while i < N and j >= 0:

        if board[i][j] == 1:
            return False

        i += 1
        j -= 1

    return True


# Recursive function
def solve(board, col):

    # All queens placed
    if col >= N:
        return True

    # Try each row
    for i in range(N):

        if is_safe(board, i, col):

            # Place queen
            board[i][col] = 1

            # Recursive call
            if solve(board, col + 1):
                return True

            # Backtracking
            board[i][col] = 0

    return False


# Create empty board dynamically
board = [[0 for i in range(N)] for j in range(N)]

# Solve problem
if solve(board, 0):

    print("\nSolution:\n")

    print_board(board)

else:

    print("No Solution")