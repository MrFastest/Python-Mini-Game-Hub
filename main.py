import tkinter as tk
from screens.home import HomeScreen
from screens.rps import RPSGame
from screens.guess import NumberGuessGame
from screens.tictactoe import TicTacToeGame


class GameApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("🎮 Mini Games Hub")
        self.geometry("900x600")
        self.resizable(False, False)

        # Gradient canvas
        self.canvas = tk.Canvas(self, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)

        self.draw_gradient()

        # Container inside canvas
        self.container = tk.Frame(self.canvas, bg="#0f172a")
        self.container.place(relwidth=1, relheight=1)

        self.frames = {}

        screens = {
            "home": HomeScreen,
            "rps": RPSGame,
            "guess": NumberGuessGame,
            "tictactoe": TicTacToeGame
        }

        for name, Screen in screens.items():
            frame = Screen(self.container, self)
            self.frames[name] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

        self.show_frame("home")

    def draw_gradient(self):
        width = 900
        height = 600

        for i in range(height):
            r = int(15 + (30 - 15) * i / height)
            g = int(23 + (41 - 23) * i / height)
            b = int(42 + (59 - 42) * i / height)

            color = f"#{r:02x}{g:02x}{b:02x}"
            self.canvas.create_line(0, i, width, i, fill=color)

    def show_frame(self, name):
        frame = self.frames[name]

        if hasattr(frame, "reset_game"):
            frame.reset_game()

        frame.tkraise()
        self.fade_in()

    def fade_in(self, step=0):
        if step > 10:
            return

        self.attributes("-alpha", step / 10)
        self.after(30, lambda: self.fade_in(step + 1))


if __name__ == "__main__":
    app = GameApp()
    app.mainloop()