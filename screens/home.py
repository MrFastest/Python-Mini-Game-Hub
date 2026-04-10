import tkinter as tk


class GameCard(tk.Frame):
    def __init__(self, parent, title, color, command):
        super().__init__(parent, bg="#1f2937", bd=0, highlightthickness=0)

        self.command = command
        self.default_bg = "#1f2937"
        self.hover_bg = color

        self.configure(width=300, height=120)
        self.pack_propagate(False)

        self.label = tk.Label(self,
                              text=title,
                              font=("Segoe UI", 16, "bold"),
                              fg="white",
                              bg=self.default_bg)
        self.label.pack(expand=True)

        # Hover effects
        self.bind("<Enter>", self.on_enter)
        self.bind("<Leave>", self.on_leave)
        self.bind("<Button-1>", lambda e: self.command())

        self.label.bind("<Enter>", self.on_enter)
        self.label.bind("<Leave>", self.on_leave)
        self.label.bind("<Button-1>", lambda e: self.command())

    def on_enter(self, e):
        self.configure(bg=self.hover_bg)
        self.label.configure(bg=self.hover_bg)

    def on_leave(self, e):
        self.configure(bg=self.default_bg)
        self.label.configure(bg=self.default_bg)


class HomeScreen(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#0f172a")

        container = tk.Frame(self, bg="#0f172a")
        container.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(container,
                 text="🎮 Mini Games Hub",
                 font=("Segoe UI", 32, "bold"),
                 fg="white",
                 bg="#0f172a").pack(pady=40)

        # Cards
        GameCard(container,
                 "Rock Paper Scissors",
                 "#22c55e",
                 lambda: controller.show_frame("rps")).pack(pady=15)

        GameCard(container,
                 "Number Guess Battle",
                 "#3b82f6",
                 lambda: controller.show_frame("guess")).pack(pady=15)
        
        GameCard(container,
         "Tic Tac Toe",
         "#f59e0b",
         lambda: controller.show_frame("tictactoe")).pack(pady=15)