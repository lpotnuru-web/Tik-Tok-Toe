import tkinter as tk
from tkinter import messagebox
import random

def check_win(board, player):
    for i in range(3):
        if all(board[i][j] == player for j in range(3)) or all(board[j][i] == player for j in range(3)):
            return True
    if all(board[i][i] == player for i in range(3)) or all(board[i][2-i] == player for i in range(3)):
        return True
    return False

def check_draw(board):
    return all(board[i][j] != ' ' for i in range(3) for j in range(3))

def on_click(row, col):
    global current_player
    if board[row][col] == ' ' and not game_over:
        board[row][col] = current_player
        buttons[row][col].config(text=current_player)

        if check_win(board, current_player):
            if mode == "Player":
                label.config(text=f"Player {current_player} won against Player {'O' if current_player == 'X' else 'X'}!")
            else:
                label.config(text="You won against Computer!" if current_player == 'X' else "Computer won against You!")
            end_game()
        elif check_draw(board):
            label.config(text="It's a Draw!")
            end_game()
        else:
            current_player = 'O' if current_player == 'X' else 'X'
            label.config(text=f"Player {current_player}'s Turn")
            if mode == "Computer" and current_player == 'O':
                computer_move()

def computer_move():
    global current_player
    if not game_over:
        empty_cells = [(i, j) for i in range(3) for j in range(3) if board[i][j] == ' ']
        row, col = random.choice(empty_cells)
        board[row][col] = current_player
        buttons[row][col].config(text=current_player)

        if check_win(board, current_player):
            label.config(text="Computer won against You!")
            end_game()
        elif check_draw(board):
            label.config(text="It's a Draw!")
            end_game()
        else:
            current_player = 'X'
            label.config(text="Player X's Turn")

def end_game():
    global game_over
    game_over = True
    next_game_prompt()

def next_game_prompt():
    choice = messagebox.askyesno("Game Over", "Would you like to start a new game?")
    if choice:
        restart_game()
    else:
        window.destroy()

def restart_game():
    global current_player, game_over, board
    current_player = 'X'
    game_over = False
    board = [[' ' for _ in range(3)] for _ in range(3)]
    label.config(text="Player X's Turn")
    for i in range(3):
        for j in range(3):
            buttons[i][j].config(text=' ')

def select_mode(selected_mode):
    global mode
    mode = selected_mode
    label.config(text="Player X's Turn")
    restart_game()

current_player = 'X'
game_over = False
mode = "Player"
board = [[' ' for _ in range(3)] for _ in range(3)]

window = tk.Tk()
window.title("Tic Tac Toe")
label = tk.Label(window, text="Choose Game Mode", font=("Arial", 16))
label.pack()

button_frame = tk.Frame(window)
button_frame.pack()

player_button = tk.Button(button_frame, text="2 Player Mode", font=("Arial", 14), command=lambda: select_mode("Player"))
player_button.grid(row=0, column=0)

computer_button = tk.Button(button_frame, text="Play with Computer", font=("Arial", 14), command=lambda: select_mode("Computer"))
computer_button.grid(row=0, column=1)

frame = tk.Frame(window)
frame.pack()

buttons = [[tk.Button(frame, text=' ', font=("Arial", 24), width=5, height=2,
                        command=lambda r=i, c=j: on_click(r, c)) for j in range(3)] for i in range(3)]

for i in range(3):
    for j in range(3):
        buttons[i][j].grid(row=i, column=j)

restart_button = tk.Button(window, text="Restart Game", font=("Arial", 14), command=restart_game)
restart_button.pack()

window.mainloop()
