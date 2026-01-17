# 3 Есть шахматная доска размером 8×8 и шахматная лошадь. Программа должна спросить у пользователя координаты ячейки поля и поставить туда коня.
# Задача программы найти и вывести путь коня, за которого он обойдет все клетки доски, становясь в каждую клеточку только один раз. (Поскольку
# процесс поиска пути для разных начальных клеток может затянуться, рекомендуется сначала испытать задачу на поле размером 6×6).В программе
# нужно использовать рекурсию.



SIZE = 6

def is_valid_move(board, row, col):
    return 0 <= row < SIZE and 0 <= col < SIZE and board[row][col] == -1

def print_board(board):
    for row in board:
        print(" ".join(f"{cell:2d}" for cell in row))
    print()

def solve_knights_tour(board, curr_row, curr_col, move_count):
    if move_count == SIZE * SIZE:
        return True

    row_moves = [2, 1, -1, -2, -2, -1, 1, 2]
    col_moves = [1, 2, 2, 1, -1, -2, -2, -1]

    for i in range(8):
        next_row = curr_row + row_moves[i]
        next_col = curr_col + col_moves[i]

        if is_valid_move(board, next_row, next_col):
            board[next_row][next_col] = move_count
            
            if solve_knights_tour(board, next_row, next_col, move_count + 1):
                return True
            
            board[next_row][next_col] = -1

    return False

board = [[-1 for _ in range(SIZE)] for _ in range(SIZE)]

try:
    start_x = int(input(f"Enter starting X (0-{SIZE-1}): "))
    start_y = int(input(f"Enter starting Y (0-{SIZE-1}): "))

    if 0 <= start_x < SIZE and 0 <= start_y < SIZE:
        board[start_x][start_y] = 0
        
        print("Calculating path... please wait")
        if solve_knights_tour(board, start_x, start_y, 1):
            print_board(board)
        else:
            print("No solution exists for this starting position")
    else:
        print("Invalid coordinates!")
except ValueError:
    print("Please enter integers")