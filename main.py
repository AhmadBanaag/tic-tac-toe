from tkinter import *
from random import randrange

window = Tk()

board = [
        ["1", "2", "3"],
        ["4", "5", "6"],
        ["7", "8", "9"]
    ]

# User moves

def display_board():
    new_board = ""
    for row in board:
        new_board += str(row) + "\n"
    return new_board

def user_move(user_choice):
    user_input = str(user_choice)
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
        label.config(text="Space Taken!")
        disable_button()

# Evaluates invalid or valid moves
def evaluate_board():
    count_space_left = 9
    for i in range(3):
        for j in range(3):
            if board[i][j] == "X" or board[i][j] == "O":
                count_space_left -= 1

    if count_space_left == 0:
        label.config(text="Game Finished!")
        disable_button()


# Computer Moves
def computer_move():
    while True:
        computer_move_col = randrange(3)
        computer_move_row = randrange(3)
        if board[computer_move_col][computer_move_row] != "X" and board[computer_move_col][computer_move_row] != "O":
            button_number = int(board[computer_move_col][computer_move_row])
            if button_number == 1:
                button.config(text="X")
            elif button_number == 4:
                button2.config(text="X")
            elif button_number == 7:
                button3.config(text="X")
            elif button_number == 2:
                button4.config(text="X")
            elif button_number == 5:
                button5.config(text="X")
            elif button_number == 8:
                button6.config(text="X")
            elif button_number == 3:
                button7.config(text="X")
            elif button_number == 6:
                button8.config(text="X")
            elif button_number == 9:
                button9.config(text="X")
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

def click(button_number):
    if button_number == 1:
        button.config(text="O")
        user_move(1)
    elif button_number == 2:
        button2.config(text="O")
        user_move(4)
    elif button_number == 3:
        button3.config(text="O")
        user_move(7)
    elif button_number == 4:
        button4.config(text="O")
        user_move(2)
    elif button_number == 5:
        button5.config(text="O")
        user_move(5)
    elif button_number == 6:
        button6.config(text="O")
        user_move(8)
    elif button_number == 7:
        button7.config(text="O")
        user_move(3)
    elif button_number == 8:
        button8.config(text="O")
        user_move(6)
    elif button_number == 9:
        button9.config(text="O")
        user_move(9)
    evaluate_board()
    print(display_board())
    computer_move()

    if verdict() == "USER":
        label.config(text="Winner: User!")
        disable_button()
    if verdict() == "COMPUTER":
        label.config(text="Winner: Computer!")
        disable_button()

def disable_button():
    button.config(state=DISABLED)
    button2.config(state=DISABLED)
    button3.config(state=DISABLED)
    button4.config(state=DISABLED)
    button5.config(state=DISABLED)
    button6.config(state=DISABLED)
    button7.config(state=DISABLED)
    button8.config(state=DISABLED)
    button9.config(state=DISABLED)

def start_game():
    # window.resizable(False, False) # Locks window size
    window.geometry("690x720")
    window.title("Tic-tac-toe")

    global button, button2, button3, button4, button5, button6, button7, button8, button9

    button = Button(window, text="MOVE", width=25, height=10)
    button.place(x=50, y=200)
    button.config(command=lambda: click(1))

    button2 = Button(window, text="MOVE", width=25, height=10)
    button2.place(x=50, y=370)
    button2.config(command=lambda: click(2))

    button3 = Button(window, text="MOVE", width=25, height=10)
    button3.place(x=50, y=540)
    button3.config(command=lambda: click(3))

    button4 = Button(window, text="MOVE", width=25, height=10)
    button4.place(x=250, y=200)
    button4.config(command=lambda: click(4))

    button5 = Button(window, text="MOVE", width=25, height=10)
    button5.place(x=250, y=370)
    button5.config(command=lambda: click(5))

    button6 = Button(window, text="MOVE", width=25, height=10)
    button6.place(x=250, y=540)
    button6.config(command=lambda: click(6))

    button7 = Button(window, text="MOVE", width=25, height=10)
    button7.place(x=450, y=200)
    button7.config(command=lambda: click(7))

    button8 = Button(window, text="MOVE", width=25, height=10)
    button8.place(x=450, y=370)
    button8.config(command=lambda: click(8))

    button9 = Button(window, text="MOVE", width=25, height=10)
    button9.place(x=450, y=540)
    button9.config(command=lambda: click(9))

    global label

    label = Label(window, width=13, height=2, borderwidth=1, relief="solid")
    label.grid(column=0, row=1, padx=100, pady=10)
    label.config(font=("Arial", 25))
    label.place(x=220, y=80)

    window.mainloop()

# Main Start
start_game()














