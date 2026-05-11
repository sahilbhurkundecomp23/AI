# N-Queens Problem using Backtracking and Branch and Bound

# Function to print the chessboard
def print_board(board, n):
    for i in range(n):
        for j in range(n):
            print(board[i][j], end=" ")
        print()


# Function to solve N-Queens
def solve_n_queens(board, col, n, left_row, upper_diagonal, lower_diagonal):

    # Base condition
    # If all queens are placed
    if col == n:
        print("Solution:")
        print_board(board, n)
        return True

    # Try placing queen in each row of current column
    for row in range(n):

        # Check whether position is safe
        if left_row[row] == 0 and lower_diagonal[row + col] == 0 and upper_diagonal[n - 1 + col - row] == 0:

            # Place queen
            board[row][col] = "Q"

            # Mark row and diagonals as occupied
            left_row[row] = 1
            lower_diagonal[row + col] = 1
            upper_diagonal[n - 1 + col - row] = 1

            # Recursive call for next column
            if solve_n_queens(board, col + 1, n, left_row, upper_diagonal, lower_diagonal):
                return True

            # Backtracking step
            # Remove queen
            board[row][col] = "."

            # Unmark row and diagonals
            left_row[row] = 0
            lower_diagonal[row + col] = 0
            upper_diagonal[n - 1 + col - row] = 0

    # If no position works
    return False


# Main function
def main():

    # Number of queens
    n = 4

    # Create empty chessboard
    board = [["." for _ in range(n)] for _ in range(n)]

    # Branch and Bound arrays

    # left_row checks if queen already exists in same row
    left_row = [0] * n

    # lower_diagonal checks lower diagonal
    lower_diagonal = [0] * (2 * n - 1)

    # upper_diagonal checks upper diagonal
    upper_diagonal = [0] * (2 * n - 1)

    # Call solving function
    if not solve_n_queens(board, 0, n, left_row, upper_diagonal, lower_diagonal):
        print("No solution exists")


# Program starts here
main()