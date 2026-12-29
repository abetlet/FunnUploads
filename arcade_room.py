# arcade_room.py
import tkinter as tk
from tkinter import messagebox
import random

def launch_arcade():
    room = tk.Toplevel()
    room.title("TaskBlaster Arcade Center v1.0")
    room.geometry("400x400")
    room.configure(bg="#c0c0c0")

    tk.Label(room, text="🕹️ Retro Gaming Mainframe", font=("MS Sans Serif", 10, "bold"), bg="#c0c0c0").pack(pady=10)

    # Game Selection Buttons
    tk.Button(room, text="Play Tic-Tac-Toe", width=20, bd=3, font=("MS Sans Serif", 9, "bold"), command=play_ttt).pack(pady=10)
    tk.Button(room, text="Play Retro Snake", width=20, bd=3, font=("MS Sans Serif", 9, "bold"), command=play_snake).pack(pady=10)

# --- 1. TIC-TAC-TOE ENGINE ---
def play_ttt():
    ttt = tk.Toplevel()
    ttt.title("Tic-Tac-Toe")
    ttt.geometry("260x280")
    ttt.configure(bg="#c0c0c0")

    current_player = "X"
    buttons = []

    def click(i):
        nonlocal current_player
        if buttons[i]["text"] == "" and current_player == "X":
            buttons[i].config(text="X", fg="#000080")
            if check_win("X"): return
            current_player = "O"
            ttt.after(300, cpu_move)

    def cpu_move():
        nonlocal current_player
        empty = [b for b in buttons if b["text"] == ""]
        if empty:
            choice = random.choice(empty)
            choice.config(text="O", fg="#800000")
            if check_win("O"): return
        current_player = "X"

    def check_win(p):
        w_combos = [[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]]
        for c in w_combos:
            if buttons[c[0]]["text"] == buttons[c[1]]["text"] == buttons[c[2]]["text"] == p:
                messagebox.showinfo("Game Over", f"Player {p} Wins!")
                ttt.destroy()
                return True
        if not [b for b in buttons if b["text"] == ""]:
            messagebox.showinfo("Game Over", "It's a Draw!")
            ttt.destroy()
            return True
        return False

    g = tk.Frame(ttt, bg="#c0c0c0"); g.pack(pady=10)
    for i in range(9):
        b = tk.Button(g, text="", font=("MS Sans Serif", 14, "bold"), width=4, height=2, command=lambda idx=i: click(idx))
        b.grid(row=i//3, column=i%3, padx=2, pady=2)
        buttons.append(b)

# --- 2. SNAKE ENGINE ---
def play_snake():
    snk = tk.Toplevel()
    snk.title("Retro Snake")
    snk.geometry("300x320")
    snk.configure(bg="#c0c0c0")

    canvas = tk.Canvas(snk, bg="#000000", width=280, height=260, relief="sunken", bd=2)
    canvas.pack(pady=10)

    snake = [[40, 40], [20, 40]]
    direction = "Right"
    food = [100, 100]
    score = 0
    running = True

    def move():
        nonlocal food, score, running
        if not running: return
        
        head = list(snake[0])
        if direction == "Right": head[0] += 20
        elif direction == "Left": head[0] -= 20
        elif direction == "Up": head[1] -= 20
        elif direction == "Down": head[1] += 20

        if head[0] < 0 or head[0] >= 280 or head[1] < 0 or head[1] >= 260 or head in snake:
            messagebox.showinfo("Game Over", f"Crash! Score: {score}")
            snk.destroy()
            running = False
            return

        snake.insert(0, head)

        if head == food:
            score += 10
            food = [random.randrange(0, 280, 20), random.randrange(0, 260, 20)]
        else:
            snake.pop()

        canvas.delete("all")
        canvas.create_rectangle(food[0], food[1], food[0]+18, food[1]+18, fill="#ff0000")
        for segment in snake:
            canvas.create_rectangle(segment[0], segment[1], segment[0]+18, segment[1]+18, fill="#00ff00")

        snk.after(150, move)

    def change_dir(e):
        nonlocal direction
        if e.keysym in ["Up", "Down", "Left", "Right"]:
            direction = e.keysym

    snk.bind("<Key>", change_dir)
    snk.after(150, move)
