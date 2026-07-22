# 0 = empty cell
board = [
    [5,3,0, 0,7,0, 0,0,0],
    [6,0,0, 1,9,5, 0,0,0],
    [0,9,8, 0,0,0, 0,6,0],
    [8,0,0, 0,6,0, 0,0,3],
    [4,0,0, 8,0,3, 0,0,1],
    [7,0,0, 0,2,0, 0,0,6],
    [0,6,0, 0,0,0, 2,8,0],
    [0,0,0, 4,1,9, 0,0,5],
    [0,0,0, 0,8,0, 0,7,9]
]

# check constraints
def isvalid(board,row,col,num):
    if num in board[row]:
        return False
    elif num in [board[r][col] for r in range(9)]:
        return False
    # Check 3x3 subgrid
    box_row,box_col = 3*(row//3), 3*(col//3)
    for r in range(box_row, box_row+3):
        for c in range(box_col, box_col+3):
            if board[r][c] == num:
                return False
    return True
# find empty cell

def empty(board):
    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                return r,c
    return None

def solve(board):
    empty_cell = empty(board)
    if not empty_cell:
        return True
    row, col = empty_cell
    for num in range(1,10):
        if isvalid(board,row,col,num):
            board[row][col] = num
            if solve(board):
                return True
            board[row][col] = 0
    return False

if solve(board):
    for row in board:
        print(row)
else:
    print("No solution exists")
