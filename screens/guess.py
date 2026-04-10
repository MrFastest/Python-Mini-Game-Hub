import tkinter as tk
import random


class NumberGuessGame(tk.Frame):
    def __init__(self, parent, main_controller):
        super().__init__(parent, bg="#1e1e2e")

        self.main_controller = main_controller

        self.main_frame = tk.Frame(self, bg="#1e1e2e")
        self.main_frame.pack(fill="both", expand=True)

        self.create_start_screen()

    # ---------------- START SCREEN ----------------
    def create_start_screen(self):
        self.clear_frame()

        tk.Label(self.main_frame, text="Number Guess Battle",
                 font=("Helvetica", 24, "bold"),
                 fg="white", bg="#1e1e2e").pack(pady=40)

        tk.Label(self.main_frame, text="Enter range (e.g. 1 100)",
                 font=("Helvetica", 14),
                 fg="#cdd6f4", bg="#1e1e2e").pack()

        self.range_entry = tk.Entry(self.main_frame, font=("Helvetica", 14))
        self.range_entry.pack(pady=10)

        tk.Button(self.main_frame, text="Start Game",
                  font=("Helvetica", 14),
                  bg="#89b4fa", fg="black",
                  command=self.start_game).pack(pady=20)

        # ✅ BACK BUTTON
        tk.Button(self.main_frame, text="⬅ Back",
                  command=lambda: self.main_controller.show_frame("home"),
                  bg="#f38ba8", fg="black").pack()

    # ---------------- INIT GAME ----------------
    def start_game(self):
        try:
            low, high = map(int, self.range_entry.get().split())
        except:
            return

        self.low = low
        self.high = high

        self.user_secret = random.randint(low, high)
        self.comp_secret = random.randint(low, high)

        self.comp_low = low
        self.comp_high = high

        self.create_game_screen()

    # ---------------- GAME SCREEN ----------------
    def create_game_screen(self):
        self.clear_frame()

        self.turn_label = tk.Label(self.main_frame, text="Computer's Turn",
                                   font=("Helvetica", 16),
                                   fg="#f9e2af", bg="#1e1e2e")
        self.turn_label.pack(pady=10)

        self.guess_label = tk.Label(self.main_frame, text="",
                                    font=("Helvetica", 20, "bold"),
                                    fg="white", bg="#1e1e2e")
        self.guess_label.pack(pady=20)

        # USER INPUT
        self.input_frame = tk.Frame(self.main_frame, bg="#1e1e2e")

        self.user_entry = tk.Entry(self.input_frame, font=("Helvetica", 14))
        self.submit_btn = tk.Button(self.input_frame,
                                   text="Submit Guess",
                                   command=self.user_guess_turn)

        # RESPONSE BUTTONS
        self.btn_frame = tk.Frame(self.main_frame, bg="#1e1e2e")

        self.high_btn = tk.Button(self.btn_frame, text="Higher",
                                  command=self.user_says_higher, bg="#a6e3a1")
        self.low_btn = tk.Button(self.btn_frame, text="Lower",
                                 command=self.user_says_lower, bg="#f38ba8")
        self.correct_btn = tk.Button(self.btn_frame, text="Correct",
                                     command=self.user_says_correct, bg="#fab387")

        self.next_turn()

    # ---------------- FLOW ----------------
    def next_turn(self):
        self.after(800, self.computer_turn)

    # ---------------- COMPUTER TURN ----------------
    def computer_turn(self):
        self.turn_label.config(text="Computer Guessing...")

        self.comp_guess = (self.comp_low + self.comp_high) // 2
        self.guess_label.config(text=f"Computer guesses: {self.comp_guess}")

        self.show_response_buttons()

    def show_response_buttons(self):
        self.btn_frame.pack(pady=20)
        self.high_btn.pack(side="left", padx=10)
        self.low_btn.pack(side="left", padx=10)
        self.correct_btn.pack(side="left", padx=10)

    def hide_response_buttons(self):
        self.btn_frame.pack_forget()

    # ---------------- USER RESPONSE TO COMPUTER ----------------
    def user_says_higher(self):
        self.comp_low = self.comp_guess + 1
        self.hide_response_buttons()
        self.user_turn()

    def user_says_lower(self):
        self.comp_high = self.comp_guess - 1
        self.hide_response_buttons()
        self.user_turn()

    def user_says_correct(self):
        self.end_game("Computer Wins!")

    # ---------------- USER TURN ----------------
    def user_turn(self):
        self.turn_label.config(text="Your Turn")
        self.guess_label.config(text="Enter your guess")

        self.input_frame.pack(pady=10)
        self.user_entry.pack(side="left", padx=10)
        self.submit_btn.pack(side="left")

    def user_guess_turn(self):
        try:
            guess = int(self.user_entry.get())
        except:
            return

        self.input_frame.pack_forget()

        self.guess_label.config(text=f"You guessed: {guess}")

        if guess == self.comp_secret:
            self.end_game("You Win!")
        elif guess < self.comp_secret:
            self.guess_label.config(text=f"{guess} → Higher")
            self.after(1000, self.next_turn)
        else:
            self.guess_label.config(text=f"{guess} → Lower")
            self.after(1000, self.next_turn)

    # ---------------- END ----------------
    def end_game(self, result):
        self.clear_frame()

        tk.Label(self.main_frame, text=result,
                 font=("Helvetica", 24, "bold"),
                 fg="#a6e3a1", bg="#1e1e2e").pack(pady=50)

        tk.Button(self.main_frame, text="Play Again",
                  font=("Helvetica", 14),
                  command=self.create_start_screen).pack(pady=10)

        tk.Button(self.main_frame, text="⬅ Home",
                  command=lambda: self.main_controller.show_frame("home")).pack()

    # ---------------- UTIL ----------------
    def clear_frame(self):
        for widget in self.main_frame.winfo_children():
            widget.destroy()

    def reset_game(self):
        self.create_start_screen()