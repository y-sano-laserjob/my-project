import tkinter as tk
import winsound
import threading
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
        self.date_label.pack(padx=40, pady=(0, 10))

        # Timer section
        self.timer_frame = tk.Frame(self.root, bg="#1a1a2e")
        self.timer_frame.pack(padx=40, pady=(10, 10))

        self.timer_label = tk.Label(
            self.timer_frame,
            text="00:00:00",
            font=("Consolas", 48, "bold"),
            fg="#16c79a",
            bg="#1a1a2e",
        )
        self.timer_label.pack()

        # Timer input (minutes and seconds)
        self.input_frame = tk.Frame(self.root, bg="#1a1a2e")
        self.input_frame.pack(pady=(0, 5))

        entry_style = dict(
            font=("Consolas", 14), width=3, justify="center",
            bg="#16213e", fg="#e94560", insertbackground="#e94560",
        )
        label_style = dict(
            font=("Consolas", 14), fg="#0f3460", bg="#1a1a2e",
        )

        tk.Label(self.input_frame, text="Min:", **label_style).pack(side=tk.LEFT, padx=(0, 3))
        self.minutes_var = tk.StringVar(value="5")
        tk.Entry(self.input_frame, textvariable=self.minutes_var, **entry_style).pack(side=tk.LEFT)

        tk.Label(self.input_frame, text="Sec:", **label_style).pack(side=tk.LEFT, padx=(10, 3))
        self.seconds_var = tk.StringVar(value="0")
        tk.Entry(self.input_frame, textvariable=self.seconds_var, **entry_style).pack(side=tk.LEFT)

        # Timer buttons
        self.btn_frame = tk.Frame(self.root, bg="#1a1a2e")
        self.btn_frame.pack(pady=(5, 20))

        btn_style = dict(
            font=("Consolas", 14, "bold"), width=8,
            bg="#16213e", activebackground="#0f3460",
            relief="flat", cursor="hand2",
        )

        self.start_btn = tk.Button(
            self.btn_frame, text="Start", fg="#16c79a",
            activeforeground="#16c79a", command=self.start_timer, **btn_style,
        )
        self.start_btn.pack(side=tk.LEFT, padx=5)

        self.stop_btn = tk.Button(
            self.btn_frame, text="Stop", fg="#e94560",
            activeforeground="#e94560", command=self.stop_timer, **btn_style,
        )
        self.stop_btn.pack(side=tk.LEFT, padx=5)

        self.reset_btn = tk.Button(
            self.btn_frame, text="Reset", fg="#0f3460",
            activeforeground="#0f3460", command=self.reset_timer, **btn_style,
        )
        self.reset_btn.pack(side=tk.LEFT, padx=5)

        # Timer state
        self.timer_remaining = 0
        self.timer_running = False
        self.timer_after_id = None
        self.alarm_playing = False

        self.update_clock()

    def update_clock(self):
        now = datetime.now()
        self.time_label.config(text=now.strftime("%H:%M:%S"))
        self.date_label.config(text=now.strftime("%Y-%m-%d  %A"))
        self.root.after(200, self.update_clock)

    def start_timer(self):
        if self.timer_running:
            return
        if self.timer_remaining == 0:
            try:
                minutes = float(self.minutes_var.get() or 0)
                seconds = float(self.seconds_var.get() or 0)
            except ValueError:
                return
            self.timer_remaining = int(minutes * 60 + seconds)
        if self.timer_remaining <= 0:
            return
        self.timer_running = True
        self.update_timer()

    def stop_timer(self):
        self.timer_running = False
        if self.timer_after_id:
            self.root.after_cancel(self.timer_after_id)
            self.timer_after_id = None

    def reset_timer(self):
        self.stop_timer()
        self.alarm_playing = False
        self.timer_remaining = 0
        self.timer_label.config(text="00:00:00", fg="#16c79a")

    def update_timer(self):
        if not self.timer_running:
            return
        if self.timer_remaining <= 0:
            self.timer_running = False
            self.timer_label.config(text="00:00:00", fg="#e94560")
            self.flash_timer(0)
            self.play_alarm()
            return
        h = self.timer_remaining // 3600
        m = (self.timer_remaining % 3600) // 60
        s = self.timer_remaining % 60
        self.timer_label.config(text=f"{h:02d}:{m:02d}:{s:02d}")
        if self.timer_remaining <= 10:
            self.timer_label.config(fg="#e94560")
        self.timer_remaining -= 1
        self.timer_after_id = self.root.after(1000, self.update_timer)

    def play_alarm(self):
        self.alarm_playing = True

        def _beep():
            for _ in range(5):
                if not self.alarm_playing:
                    break
                winsound.Beep(1000, 300)
                winsound.Beep(1500, 300)

        threading.Thread(target=_beep, daemon=True).start()

    def flash_timer(self, count):
        if count >= 6:
            self.timer_label.config(fg="#16c79a")
            return
        color = "#e94560" if count % 2 == 0 else "#1a1a2e"
        self.timer_label.config(fg=color)
        self.root.after(500, self.flash_timer, count + 1)

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    ClockApp().run()
