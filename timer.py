import tkinter as tk

class TimerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("计时器")
        self.elapsed_seconds = 0
        self.running = False

        self.time_label = tk.Label(root, text=self._format_time(), font=("Arial", 48), width=10)
        self.time_label.pack(padx=20, pady=20)

        button_frame = tk.Frame(root)
        button_frame.pack(pady=10)

        self.start_button = tk.Button(button_frame, text="开始", width=10, command=self.start)
        self.start_button.grid(row=0, column=0, padx=5)

        self.stop_button = tk.Button(button_frame, text="停止", width=10, command=self.stop)
        self.stop_button.grid(row=0, column=1, padx=5)

        self.reset_button = tk.Button(button_frame, text="重置", width=10, command=self.reset)
        self.reset_button.grid(row=0, column=2, padx=5)

        self._update_timer()

    def _format_time(self):
        hours = self.elapsed_seconds // 3600
        minutes = (self.elapsed_seconds % 3600) // 60
        seconds = self.elapsed_seconds % 60
        return f"{hours:02d}:{minutes:02d}:{seconds:02d}"

    def _update_timer(self):
        if self.running:
            self.elapsed_seconds += 1
            self.time_label.config(text=self._format_time())
        self.root.after(1000, self._update_timer)

    def start(self):
        self.running = True

    def stop(self):
        self.running = False

    def reset(self):
        self.running = False
        self.elapsed_seconds = 0
        self.time_label.config(text=self._format_time())

if __name__ == "__main__":
    root = tk.Tk()
    app = TimerApp(root)
    root.mainloop()
