
# Experiment 2: 8-Queen Problem

board = [-1] * 8

def solve(row):
    if row == 8:
        return True

    for col in range(8):
        if all(board[r] != col and
               abs(board[r]-col) != row-r
               for r in range(row)):

            board[row] = col

            if solve(row+1):
                return True

    return False

solve(0)

for col in board:
    print("." * col + "Q" + "." * (7-col))
