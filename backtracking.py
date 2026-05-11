# N-Queens using Backtracking

def print_board(board, n):
    for i in range(n):
        for j in range(n):
            print(board[i][j], end=" ")
        print()
    print()


def is_safe(board, row, col, n):

    # Check left side of current row
    for j in range(col):
        if board[row][j] == "Q":
            return False

    # Check upper-left diagonal
    i = row
    j = col
    while i >= 0 and j >= 0:
        if board[i][j] == "Q":
            return False
        i -= 1
        j -= 1

    # Check lower-left diagonal
    i = row
    j = col
    while i < n and j >= 0:
        if board[i][j] == "Q":
            return False
        i += 1
        j -= 1

    return True


def solve_backtracking(board, col, n):

    # If all queens are placed
    if col >= n:
        return True

    # Try placing queen in each row of current column
    for row in range(n):

        if is_safe(board, row, col, n):
            board[row][col] = "Q"

            if solve_backtracking(board, col + 1, n):
                return True

            # Backtrack
            board[row][col] = "."

    return False


# Main Program
n = 4

board = [["." for j in range(n)] for i in range(n)]

if solve_backtracking(board, 0, n):
    print("Solution using Backtracking:")
    print_board(board, n)
else:
    print("No solution exists")