"""
The Most Dangerous Writing App - desktop edition (Day 90, 100 Days of Code)

Start typing. If you stop for more than 5 seconds, everything you wrote is erased.
Uses only the standard library (tkinter), so there is nothing to install.
"""
import time
import tkinter as tk

TIMEOUT = 5.0          # seconds of silence before the text is deleted
TICK_MS = 50           # how often the countdown refreshes
IGNORED_KEYS = {
    "Shift_L", "Shift_R", "Control_L", "Control_R", "Alt_L", "Alt_R",
    "Caps_Lock", "Meta_L", "Meta_R", "Super_L", "Super_R", "Escape",
}

CALM = (38, 120, 110)    # teal: plenty of time
DANGER = (200, 40, 40)   # red: about to lose everything
BG = "#EEF1F5"
INK = "#1B2430"
BAR_WIDTH = 760


def blend(c1, c2, t):
    """Mix two RGB colours. t=0 gives c1, t=1 gives c2."""
    return "#%02x%02x%02x" % tuple(int(a + (b - a) * t) for a, b in zip(c1, c2))


class DangerousWritingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("The Most Dangerous Writing App")
        self.root.configure(bg=BG, padx=30, pady=20)
        self.root.minsize(700, 560)

        self.last_keypress = None   # None until the first keystroke
        self.running = False

        self.title = tk.Label(
            root, text="Keep writing. Stop for 5 seconds and it all disappears.",
            font=("Georgia", 16), bg=BG, fg=INK,
        )
        self.title.pack(pady=(0, 10))

        self.bar = tk.Canvas(root, width=BAR_WIDTH, height=10, bg="#D5DBE4",
                             highlightthickness=0)
        self.bar_fill = self.bar.create_rectangle(0, 0, BAR_WIDTH, 10, width=0,
                                                  fill=blend(CALM, DANGER, 0))
        self.bar.pack(pady=(0, 6))

        self.status = tk.Label(root, text="Type anything to begin.",
                               font=("Georgia", 11, "italic"), bg=BG, fg=INK)
        self.status.pack(pady=(0, 10))

        self.text = tk.Text(
            root, width=80, height=18, wrap="word", font=("Georgia", 15),
            bg="white", fg=INK, insertbackground=INK, relief="flat",
            padx=18, pady=14, undo=False,
        )
        self.text.pack(fill="both", expand=True)
        self.text.bind("<Key>", self.on_key)
        self.text.focus_set()

        self.counter = tk.Label(root, text="0 words", font=("Georgia", 10),
                                bg=BG, fg=INK)
        self.counter.pack(anchor="e", pady=(8, 0))

        self.tick()

    # --- events -----------------------------------------------------------
    def on_key(self, event):
        if event.keysym in IGNORED_KEYS:
            return
        self.last_keypress = time.time()
        if not self.running:
            self.running = True
            self.status.config(text="Don't stop.")

    # --- the countdown loop ----------------------------------------------
    def tick(self):
        if self.running:
            elapsed = time.time() - self.last_keypress
            remaining = max(TIMEOUT - elapsed, 0)
            danger = 1 - remaining / TIMEOUT          # 0 = safe, 1 = about to wipe

            colour = blend(CALM, DANGER, danger)
            self.bar.coords(self.bar_fill, 0, 0, BAR_WIDTH * remaining / TIMEOUT, 10)
            self.bar.itemconfig(self.bar_fill, fill=colour)
            self.text.config(fg=blend((27, 36, 48), DANGER, danger ** 2))
            self.status.config(text=f"{remaining:0.1f}s left", fg=colour)

            words = len(self.text.get("1.0", "end-1c").split())
            self.counter.config(text=f"{words} words")

            if remaining <= 0:
                self.wipe(words)
        self.root.after(TICK_MS, self.tick)

    def wipe(self, lost_words):
        self.text.delete("1.0", tk.END)
        self.running = False
        self.last_keypress = None
        self.bar.coords(self.bar_fill, 0, 0, BAR_WIDTH, 10)
        self.bar.itemconfig(self.bar_fill, fill=blend(CALM, DANGER, 0))
        self.text.config(fg=INK)
        self.counter.config(text="0 words")
        self.status.config(
            text=f"Gone. You lost {lost_words} words. Start again whenever you're ready.",
            fg=INK,
        )


if __name__ == "__main__":
    root = tk.Tk()
    DangerousWritingApp(root)
    root.mainloop()