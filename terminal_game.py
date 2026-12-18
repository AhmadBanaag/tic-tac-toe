from random import randrange

board = [
        ["1", "2", "3"],
        ["4", "5", "6"],
        ["7", "8", "9"]
    ]

# Displays board
def display_board():
        new_board = ""
        for row in board:
            new_board += str(row) + "\n"
        return new_board

# User moves
def user_move():
    user_input = str(input("Enter move: "))
    temp_move_col = 0
    temp_move_row = 0
    move_available = False
    user_move_col = 0
    for row in board:
        user_move_row = 0
        for item in row:
            if item == user_input:
                move_available = True
                temp_move_col = user_move_col
                temp_move_row = user_move_row
            user_move_row += 1
        user_move_col += 1

    if move_available:
        board[temp_move_col][temp_move_row] = "O"
    else:
        print("Space Taken!")

# Evaluates invalid or valid moves
def evaluate_board():
    count_space_left = 8
    for i in range(3):
        for j in range(3):
            if board[i][j] == "X" or board[i][j] == "O":
                count_space_left -= 1

    if count_space_left == 0:
        return True

    return False

# Computer Moves
def computer_move():
    while True:
        computer_move_col = randrange(3)
        computer_move_row = randrange(3)
        if board[computer_move_col][computer_move_row] != "X" and board[computer_move_col][computer_move_row] != "O":
            board[computer_move_col][computer_move_row] = "X"
            break

# Check winning positions
def verdict():
    combi_win = {
        1 : [
            board[0][0],
            board[0][1],
            board[0][2]
        ],
        2 : [
            board[1][0],
            board[1][1],
            board[1][2]
        ],
        3 : [
            board[2][0],
            board[2][1],
            board[2][2]
        ],
        4 : [
            board[0][0],
            board[1][1],
            board[2][2]
        ],
        5 : [
            board[0][2],
            board[1][1],
            board[2][0]
        ],
        6 : [
            board[0][0],
            board[1][0],
            board[2][0]
        ],
        7 : [
            board[0][1],
            board[1][1],
            board[2][1]
        ],
        8 : [
            board[0][2],
            board[1][2],
            board[2][2]
        ]
    }

    winner = ""

    for i in range(1, 8):
        if combi_win[i][0] == "O" and combi_win[i][1] == "O" and combi_win[i][2] == "O":
            winner = "USER"

        if combi_win[i][0] == "X" and combi_win[i][1] == "X" and combi_win[i][2] == "X":
            winner = "COMPUTER"

    if winner is not None:
        return winner

    return None


while True:
    evaluate_board()

    if evaluate_board():
        print("Thank you for playing!")
        break

    print("Computer moves: ")
    computer_move()
    print(display_board())

    if verdict() == "COMPUTER":
        print("Winner: Computer!")
        break

    if verdict() == "USER":
        print("Winner: User!")
        break

    user_move()
    print(display_board())
















