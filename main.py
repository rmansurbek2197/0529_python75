import tkinter as tk
from tkinter import messagebox
import time

class StudyTimer:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Study Timer")
        self.label = tk.Label(self.root, text="00:00:00", font=("Helvetica", 24))
        self.label.pack()
        self.seconds = 0
        self.running = False
        self.button = tk.Button(self.root, text="Start", command=self.start)
        self.button.pack()
        self.reset_button = tk.Button(self.root, text="Reset", command=self.reset)
        self.reset_button.pack()

    def start(self):
        self.running = True
        self.button.config(text="Stop", command=self.stop)
        self.update_timer()

    def stop(self):
        self.running = False
        self.button.config(text="Start", command=self.start)

    def reset(self):
        self.running = False
        self.seconds = 0
        self.label.config(text="00:00:00")
        self.button.config(text="Start", command=self.start)

    def update_timer(self):
        if self.running:
            hours, remainder = divmod(self.seconds, 3600)
            minutes, seconds = divmod(remainder, 60)
            self.label.config(text="{:02}:{:02}:{:02}".format(int(hours), int(minutes), int(seconds)))
            self.seconds += 1
            self.root.after(1000, self.update_timer)

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    timer = StudyTimer()
    timer.run()