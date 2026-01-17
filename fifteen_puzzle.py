# 4 создать игру "пятнашки"

import random

SIZE = 4
EMPTY = 0

def create_board():
    board = list(range(1, SIZE * SIZE)) + [EMPTY]
    return [board[i:i+SIZE] for i in range(0, len(board), SIZE)]

def find_position(board, value):
    for r in range(SIZE):
        for c in range(SIZE):
            if board[r][c] == value:
                return r, c
    return None

def get_possible_moves(r, c):
    moves = []
    if r > 0: moves.append((r - 1, c))
    if r < SIZE - 1: moves.append((r + 1, c))
    if c > 0: moves.append((r, c - 1)) # Left
    if c < SIZE - 1: moves.append((r, c + 1))
    return moves

def shuffle_board(board, steps=100):
    curr_r, curr_c = find_position(board, EMPTY)
    for _ in range(steps):
        moves = get_possible_moves(curr_r, curr_c)
        next_r, next_c = random.choice(moves)
        board[curr_r][curr_c], board[next_r][next_c] = board[next_r][next_c], board[curr_r][curr_c]
        curr_r, curr_c = next_r, next_c

def print_board(board):
    print("-" * 13)
    for row in board:
        print("|" + "".join(f"{str(val) if val != EMPTY else ' ':>3}" for val in row) + "|")
    print("-" * 13)

def is_solved(board):
    current = 1
    for r in range(SIZE):
        for c in range(SIZE):
            if r == SIZE - 1 and c == SIZE - 1:
                return board[r][c] == EMPTY
            if board[r][c] != current:
                return False
            current += 1
    return True

def play():
    board = create_board()
    shuffle_board(board)
    steps = 0
    
    while not is_solved(board):
        print_board(board)
        try:
            move = int(input("Enter number to move (or 0 to exit): "))
            if move == 0: break
            
            val_r, val_c = find_position(board, move)
            emp_r, emp_c = find_position(board, EMPTY)
            
            if abs(val_r - emp_r) + abs(val_c - emp_c) == 1:
                board[val_r][val_c], board[emp_r][emp_c] = board[emp_r][emp_c], board[val_r][val_c]
                steps += 1
            else:
                print("Invalid move! The number must be next to the empty space")
        except (ValueError, TypeError):
            print("Please enter a valid number on the board")

    if is_solved(board):
        print_board(board)
        print(f"Congratulations! You solved it in {steps} steps!")

if __name__ == "__main__":
    print("Welcome to 15 Puzzle!")
    play()