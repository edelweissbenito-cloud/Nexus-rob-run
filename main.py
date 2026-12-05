import tkinter as tk

BG = "#100b1c"
PANEL = "#1b1230"
PANEL2 = "#24163d"
PURPLE = "#a855f7"
PINK = "#e879f9"
TEXT = "#f4eaff"
MUTED = "#b9a8d1"
GREEN = "#9ee6c0"

class ModMenu(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("ROB RUN | Purple Mod Menu — Demo")
        self.geometry("760x540")
        self.minsize(700, 500)
        self.configure(bg=BG)

        header = tk.Frame(self, bg=BG)
        header.pack(fill="x", padx=24, pady=(20, 10))
        tk.Label(header, text="ROB RUN", bg=BG, fg=TEXT,
                 font=("Segoe UI", 22, "bold")).pack(side="left")
        tk.Label(header, text="PURPLE MOD MENU / VISUAL DEMO",
                 bg=BG, fg=PINK, font=("Segoe UI", 9, "bold")).pack(side="left", padx=14, pady=(9,0))

        tk.Label(self, text="● DEMO MODE — No connection to game",
                 bg=PANEL, fg=GREEN, anchor="w", padx=14, pady=9,
                 font=("Segoe UI", 9, "bold")).pack(fill="x", padx=24, pady=(0, 14))

        tabs = tk.Frame(self, bg=BG)
        tabs.pack(fill="both", expand=True, padx=24, pady=(0, 12))
        self.pages = {}
        self.current = None
        bar = tk.Frame(tabs, bg=BG)
        bar.pack(fill="x")
        body = tk.Frame(tabs, bg=BG)
        body.pack(fill="both", expand=True)
        for name in ("Overview", "ESP", "Movement", "Teleport", "Player Info"):
            page = tk.Frame(body, bg=BG)
            self.pages[name] = page
            tk.Button(bar, text=name, command=lambda n=name: self.show(n),
                      bg=PANEL2, fg=TEXT, activebackground=PURPLE,
                      activeforeground="white", relief="flat",
                      padx=12, pady=9, cursor="hand2").pack(side="left", padx=(0,5), pady=(0,10))
        self.body = body
        self.add_card("Overview", "Welcome", "Standalone purple UI prototype for ROB RUN.")
        self.add_card("Overview", "Panels", "ESP • Movement • Teleport • Player Info")
        self.add_card("Overview", "Safety", "This demo does not connect to the game, inspect or modify game memory, inject code, automate input, or bypass anti-cheat.")
        for title, entries in {
            "ESP": ["Player highlight (visual demo)", "Object markers (visual demo)", "Distance labels (visual demo)"],
            "Movement": ["Speed control (demo only)", "Jump control (demo only)", "Fly preview (demo only)", "Noclip preview (demo only)"],
            "Teleport": ["Waypoint A (placeholder)", "Waypoint B (placeholder)", "Safe zone (placeholder)"],
        }.items():
            for entry in entries:
                self.add_toggle(title, entry)
        self.add_card("Player Info", "Player", "Demo Player")
        self.add_card("Player Info", "Status", "Offline / Not connected")
        self.add_card("Player Info", "Coordinates", "X: —   Y: —   Z: —")
        self.show("Overview")
        tk.Label(self, text="Standalone UI prototype • Switches only change this window",
                 bg=BG, fg=MUTED, font=("Segoe UI", 8)).pack(pady=(0,12))

    def add_card(self, page, title, description):
        box = tk.Frame(self.pages[page], bg=PANEL, highlightthickness=1, highlightbackground="#432565")
        box.pack(fill="x", padx=18, pady=8)
        tk.Label(box, text=title, bg=PANEL, fg=TEXT,
                 font=("Segoe UI", 12, "bold")).pack(anchor="w", padx=15, pady=(11,3))
        tk.Label(box, text=description, bg=PANEL, fg=MUTED,
                 font=("Segoe UI", 9), wraplength=650, justify="left").pack(anchor="w", padx=15, pady=(0,11))

    def add_toggle(self, page, label):
        row = tk.Frame(self.pages[page], bg=PANEL, highlightthickness=1, highlightbackground="#432565")
        row.pack(fill="x", padx=18, pady=6)
        tk.Label(row, text=label, bg=PANEL, fg=TEXT, font=("Segoe UI", 10)).pack(side="left", padx=14, pady=12)
        tk.Checkbutton(row, text="ON", bg=PANEL, fg=PURPLE, selectcolor=PANEL2,
                       activebackground=PANEL, activeforeground=PINK,
                       font=("Segoe UI", 9, "bold")).pack(side="right", padx=14)

    def show(self, name):
        if self.current:
            self.current.pack_forget()
        self.current = self.pages[name]
        self.current.pack(fill="both", expand=True)

if __name__ == "__main__":
    ModMenu().mainloop()
