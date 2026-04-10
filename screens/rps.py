import tkinter as tk
from tkinter import messagebox
import random


class RPSGame(tk.Frame):
    def __init__(self, parent, main_controller):
        super().__init__(parent, bg="#1e1e2f")

        self.main_controller = main_controller

        # Game State
        self.rounds = 0
        self.current_round = 0
        self.user_wins = 0
        self.computer_wins = 0

        self.frames = {}

        for F in (StartFrame, GameFrame, EndFrame):
            frame = F(self, self)
            self.frames[F] = frame
            frame.place(relwidth=1, relheight=1)

        self.show_frame(StartFrame)

    def show_frame(self, frame_class):
        frame = self.frames[frame_class]
        frame.tkraise()

    def reset_game(self):
        self.rounds = 0
        self.current_round = 0
        self.user_wins = 0
        self.computer_wins = 0
        self.show_frame(StartFrame)


# ---------------- START SCREEN ---------------- #
class StartFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#1e1e2f")
        self.controller = controller
        self.parent = parent  # IMPORTANT for main controller

        tk.Label(self,
                 text="Rock Paper Scissors",
                 font=("Arial", 20, "bold"),
                 bg="#1e1e2f", fg="white").pack(pady=20)

        self.entry = tk.Entry(self, font=("Arial", 14), fg="gray", justify="center")
        self.entry.insert(0, "Enter number of rounds")
        self.entry.pack(pady=10, ipadx=10, ipady=5)

        self.entry.bind("<FocusIn>", self.clear_placeholder)
        self.entry.bind("<FocusOut>", self.add_placeholder)

        tk.Button(self,
                  text="Start Game",
                  command=self.start_game,
                  bg="#4CAF50", fg="white").pack(pady=10)

        # ✅ BACK BUTTON FIXED
        tk.Button(self,
                  text="⬅ Back",
                  command=lambda: self.parent.main_controller.show_frame("home"),
                  bg="#f44336", fg="white").pack(pady=10)

    def clear_placeholder(self, event):
        if self.entry.get() == "Enter number of rounds":
            self.entry.delete(0, tk.END)
            self.entry.config(fg="black")

    def add_placeholder(self, event):
        if self.entry.get() == "":
            self.entry.insert(0, "Enter number of rounds")
            self.entry.config(fg="gray")

    def start_game(self):
        value = self.entry.get()

        if value == "Enter number of rounds" or value.strip() == "":
            messagebox.showerror("Error", "Please enter number of rounds")
            return

        try:
            rounds = int(value)

            if rounds <= 0:
                messagebox.showerror("Error", "Rounds must be greater than 0")
                return

            c = self.controller
            c.rounds = rounds
            c.current_round = 0
            c.user_wins = 0
            c.computer_wins = 0

            c.show_frame(GameFrame)

        except ValueError:
            messagebox.showerror("Error", "Enter a valid number")


# ---------------- GAME SCREEN ---------------- #
class GameFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#1e1e2f")
        self.controller = controller

        self.result_label = tk.Label(self, font=("Arial", 12),
                                     bg="#1e1e2f", fg="white")
        self.result_label.pack(pady=10)

        self.score_label = tk.Label(self, font=("Arial", 12),
                                    bg="#1e1e2f", fg="white")
        self.score_label.pack()

        self.round_label = tk.Label(self, font=("Arial", 12),
                                    bg="#1e1e2f", fg="white")
        self.round_label.pack(pady=5)

        btn_frame = tk.Frame(self, bg="#1e1e2f")
        btn_frame.pack(pady=20)

        tk.Button(btn_frame, text="Rock",
                  command=lambda: self.play("rock"),
                  bg="#2196F3", fg="white", width=10).grid(row=0, column=0, padx=10)

        tk.Button(btn_frame, text="Paper",
                  command=lambda: self.play("paper"),
                  bg="#9C27B0", fg="white", width=10).grid(row=0, column=1, padx=10)

        tk.Button(btn_frame, text="Scissors",
                  command=lambda: self.play("scissors"),
                  bg="#f44336", fg="white", width=10).grid(row=0, column=2, padx=10)

        # ✅ BACK BUTTON
        tk.Button(self, text="⬅ Back",
                  command=lambda: parent.main_controller.show_frame("home"),
                  bg="#f44336", fg="white").pack(pady=10)

    def play(self, user_input):
        c = self.controller

        if c.current_round >= c.rounds:
            return

        computer_pick = random.choice(["rock", "paper", "scissors"])

        if user_input == computer_pick:
            result = "Draw"
        elif (user_input == "rock" and computer_pick == "scissors") or \
             (user_input == "paper" and computer_pick == "rock") or \
             (user_input == "scissors" and computer_pick == "paper"):
            result = "You Won"
            c.user_wins += 1
        else:
            result = "You Lost"
            c.computer_wins += 1

        c.current_round += 1

        self.update_labels(user_input, computer_pick, result)

        self.flash_effect()

        if c.current_round == c.rounds:
            self.after(800, lambda: c.show_frame(EndFrame))

    def update_labels(self, user, comp, result):
        c = self.controller
        self.result_label.config(text=f"You: {user} | Computer: {comp} → {result}")
        self.score_label.config(text=f"You: {c.user_wins} | Computer: {c.computer_wins}")
        self.round_label.config(text=f"Round: {c.current_round}/{c.rounds}")

    def flash_effect(self):
        self.configure(bg="#2e2e4f")
        self.after(100, lambda: self.configure(bg="#1e1e2f"))


# ---------------- END SCREEN ---------------- #
class EndFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#1e1e2f")
        self.controller = controller
        self.parent = parent

        self.result = tk.Label(self, font=("Arial", 16, "bold"),
                               bg="#1e1e2f", fg="white")
        self.result.pack(pady=30)

        tk.Button(self, text="Play Again",
                  command=self.play_again,
                  bg="#4CAF50", fg="white").pack(pady=10)

        tk.Button(self, text="⬅ Home",
                  command=lambda: self.parent.main_controller.show_frame("home"),
                  bg="#f44336", fg="white").pack()

    def tkraise(self, *args, **kwargs):
        super().tkraise(*args, **kwargs)

        c = self.controller

        if c.user_wins > c.computer_wins:
            text = "🎉 You Won!"
        elif c.user_wins < c.computer_wins:
            text = "😢 You Lost!"
        else:
            text = "🤝 Draw!"

        self.result.config(text=text)

    def play_again(self):
        self.controller.reset_game()