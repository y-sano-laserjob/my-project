import tkinter as tk
from datetime import datetime


class ClockApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Clock")
        self.root.configure(bg="#1a1a2e")
        self.root.resizable(True, True)

        # Time display
        self.time_label = tk.Label(
            self.root,
            font=("Consolas", 72, "bold"),
            fg="#e94560",
            bg="#1a1a2e",
        )
        self.time_label.pack(padx=40, pady=(30, 5))

        # Date display
        self.date_label = tk.Label(
            self.root,
            font=("Consolas", 20),
            fg="#0f3460",
            bg="#1a1a2e",
        )
        self.date_label.pack(padx=40, pady=(0, 30))

        self.update_clock()

    def update_clock(self):
        now = datetime.now()
        self.time_label.config(text=now.strftime("%H:%M:%S"))
        self.date_label.config(text=now.strftime("%Y-%m-%d  %A"))
        self.root.after(200, self.update_clock)

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    ClockApp().run()
