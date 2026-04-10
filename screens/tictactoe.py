import tkinter as tk
import random


class TicTacToeGame(tk.Frame):
    def __init__(self, parent, main_controller):
        super().__init__(parent, bg="#1e1e2e")

        self.main_controller = main_controller

        self.board = [["" for _ in range(3)] for _ in range(3)]
        self.buttons = [[None for _ in range(3)] for _ in range(3)]

        self.current_player = "X"
        self.hard_mode = True

        self.show_difficulty()

    # ---------------- DIFFICULTY ----------------
    def show_difficulty(self):
        self.clear()

        tk.Label(self, text="Tic Tac Toe",
                 font=("Segoe UI", 28, "bold"),
                 fg="white", bg="#1e1e2e").pack(pady=30)

        tk.Label(self, text="Choose Difficulty",
                 font=("Segoe UI", 16),
                 fg="#cdd6f4", bg="#1e1e2e").pack(pady=10)

        tk.Button(self, text="Normal",
                  width=15,
                  command=lambda: self.start_game(False),
                  bg="#3b82f6", fg="white").pack(pady=10)

        tk.Button(self, text="Hard (AI)",
                  width=15,
                  command=lambda: self.start_game(True),
                  bg="#22c55e", fg="white").pack(pady=10)

        tk.Button(self, text="⬅ Back",
                  command=lambda: self.main_controller.show_frame("home"),
                  bg="#ef4444", fg="white").pack(pady=20)

    # ---------------- START ----------------
    def start_game(self, hard):
        self.hard_mode = hard
        self.reset_board()
        self.build_board()

    # ---------------- BOARD UI ----------------
    def build_board(self):
        self.clear()

        self.status = tk.Label(self,
                               text="Your Turn (X)",
                               font=("Segoe UI", 16),
                               fg="#f9e2af", bg="#1e1e2e")
        self.status.pack(pady=10)

        grid = tk.Frame(self, bg="#1e1e2e")
        grid.pack(pady=20)

        for r in range(3):
            for c in range(3):
                btn = tk.Button(grid,
                                text="",
                                font=("Segoe UI", 24, "bold"),
                                width=4, height=2,
                                bg="#111827", fg="white",
                                command=lambda r=r, c=c: self.make_move(r, c))
                btn.grid(row=r, column=c, padx=5, pady=5)
                self.buttons[r][c] = btn

        tk.Button(self, text="Restart",
                  command=self.show_difficulty,
                  bg="#3b82f6", fg="white").pack(pady=10)

        tk.Button(self, text="⬅ Home",
                  command=lambda: self.main_controller.show_frame("home"),
                  bg="#ef4444", fg="white").pack()

    # ---------------- GAME LOGIC ----------------
    def make_move(self, r, c):
        if self.board[r][c] == "" and self.current_player == "X":
            self.board[r][c] = "X"
            self.buttons[r][c].config(text="X")

            if self.check_winner("X"):
                self.end_game("You Win!")
                return

            if self.is_draw():
                self.end_game("Draw!")
                return

            self.current_player = "O"
            self.after(500, self.computer_move)

    def computer_move(self):
        if self.hard_mode:
            best_score = float("-inf")
            move = None

            for r in range(3):
                for c in range(3):
                    if self.board[r][c] == "":
                        self.board[r][c] = "O"
                        score = self.minimax(False)
                        self.board[r][c] = ""

                        if score > best_score:
                            best_score = score
                            move = (r, c)
        else:
            empty = [(r, c) for r in range(3) for c in range(3) if self.board[r][c] == ""]
            move = random.choice(empty)

        if move:
            r, c = move
            self.board[r][c] = "O"
            self.buttons[r][c].config(text="O")

        if self.check_winner("O"):
            self.end_game("Computer Wins!")
            return

        if self.is_draw():
            self.end_game("Draw!")
            return

        self.current_player = "X"

    # ---------------- MINIMAX ----------------
    def minimax(self, is_max):
        if self.check_winner("O"):
            return 1
        if self.check_winner("X"):
            return -1
        if self.is_draw():
            return 0

        if is_max:
            best = float("-inf")
            for r in range(3):
                for c in range(3):
                    if self.board[r][c] == "":
                        self.board[r][c] = "O"
                        score = self.minimax(False)
                        self.board[r][c] = ""
                        best = max(best, score)
            return best
        else:
            best = float("inf")
            for r in range(3):
                for c in range(3):
                    if self.board[r][c] == "":
                        self.board[r][c] = "X"
                        score = self.minimax(True)
                        self.board[r][c] = ""
                        best = min(best, score)
            return best

    # ---------------- CHECKS ----------------
    def check_winner(self, p):
        for i in range(3):
            if all(self.board[i][j] == p for j in range(3)):
                return True
            if all(self.board[j][i] == p for j in range(3)):
                return True

        if all(self.board[i][i] == p for i in range(3)) or \
           all(self.board[i][2 - i] == p for i in range(3)):
            return True

        return False

    def is_draw(self):
        return all(self.board[r][c] != "" for r in range(3) for c in range(3))

    # ---------------- END ----------------
    def end_game(self, msg):
        self.clear()

        tk.Label(self, text=msg,
                 font=("Segoe UI", 26, "bold"),
                 fg="#a6e3a1", bg="#1e1e2e").pack(pady=40)

        tk.Button(self, text="Play Again",
                  command=self.show_difficulty).pack(pady=10)

        tk.Button(self, text="⬅ Home",
                  command=lambda: self.main_controller.show_frame("home")).pack()

    # ---------------- UTIL ----------------
    def clear(self):
        for w in self.winfo_children():
            w.destroy()

    def reset_board(self):
        self.board = [["" for _ in range(3)] for _ in range(3)]
        self.current_player = "X"

    def reset_game(self):
        self.show_difficulty()