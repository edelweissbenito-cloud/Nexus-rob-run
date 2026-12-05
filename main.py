"""
ROB RUN Purple Menu v2 — standalone control-panel and local simulator.
This app does NOT connect to ROB RUN or interact with its process.
All controls affect only the built-in local simulator.
"""
import json
import tkinter as tk
from tkinter import ttk
from pathlib import Path

BG = "#100b1c"
PANEL = "#1b1230"
PANEL2 = "#24163d"
PURPLE = "#a855f7"
PINK = "#e879f9"
TEXT = "#f4eaff"
MUTED = "#b9a8d1"
GREEN = "#9ee6c0"
SETTINGS_FILE = Path.home() / "ROB_RUN_Purple_settings.json"

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("ROB RUN | Purple Mod Menu v2 — Local Simulator")
        self.geometry("900x650")
        self.minsize(820, 600)
        self.configure(bg=BG)
        self.settings = self.load_settings()
        self.player_x, self.player_y = 250, 190
        self.speed = tk.DoubleVar(value=float(self.settings.get("speed", 5)))
        self.jump = tk.DoubleVar(value=float(self.settings.get("jump", 5)))
        self.esp = tk.BooleanVar(value=self.settings.get("esp", True))
        self.markers = tk.BooleanVar(value=self.settings.get("markers", False))
        self.labels = tk.BooleanVar(value=self.settings.get("labels", True))
        self.fly = tk.BooleanVar(value=self.settings.get("fly", False))
        self.noclip = tk.BooleanVar(value=self.settings.get("noclip", False))
        self.status = tk.StringVar(value="Ready — local simulator only")

        header = tk.Frame(self, bg=BG)
        header.pack(fill="x", padx=22, pady=(18, 10))
        tk.Label(header, text="ROB RUN", bg=BG, fg=TEXT,
                 font=("Segoe UI", 22, "bold")).pack(side="left")
        tk.Label(header, text="PURPLE MOD MENU  /  V2",
                 bg=BG, fg=PINK, font=("Segoe UI", 9, "bold")).pack(side="left", padx=14, pady=(9,0))

        tk.Label(self, textvariable=self.status, bg=PANEL, fg=GREEN,
                 anchor="w", padx=14, pady=9, font=("Segoe UI", 9, "bold")
                 ).pack(fill="x", padx=22, pady=(0, 12))

        body = tk.Frame(self, bg=BG)
        body.pack(fill="both", expand=True, padx=22, pady=(0, 12))
        nav = tk.Frame(body, bg=BG)
        nav.pack(fill="x")
        self.content = tk.Frame(body, bg=BG)
        self.content.pack(fill="both", expand=True)
        self.pages = {}
        for page in ("Simulator", "ESP", "Movement", "Teleport", "Settings"):
            frame = tk.Frame(self.content, bg=BG)
            self.pages[page] = frame
            tk.Button(nav, text=page, command=lambda p=page: self.show_page(p),
                      bg=PANEL2, fg=TEXT, activebackground=PURPLE,
                      activeforeground="white", relief="flat", padx=16, pady=9,
                      cursor="hand2").pack(side="left", padx=(0,6), pady=(0,10))

        self.build_simulator()
        self.build_esp()
        self.build_movement()
        self.build_teleport()
        self.build_settings()
        self.show_page("Simulator")
        tk.Label(self, text="Standalone demo • Controls affect only this window, not the online game",
                 bg=BG, fg=MUTED, font=("Segoe UI", 8)).pack(pady=(0,10))
        self.protocol("WM_DELETE_WINDOW", self.on_close)
        self.bind("<Up>", lambda e: self.move_player(0, -1))
        self.bind("<Down>", lambda e: self.move_player(0, 1))
        self.bind("<Left>", lambda e: self.move_player(-1, 0))
        self.bind("<Right>", lambda e: self.move_player(1, 0))

    def load_settings(self):
        try:
            return json.loads(SETTINGS_FILE.read_text(encoding="utf-8"))
        except Exception:
            return {}

    def save_settings(self):
        data = {
            "speed": self.speed.get(), "jump": self.jump.get(),
            "esp": self.esp.get(), "markers": self.markers.get(),
            "labels": self.labels.get(), "fly": self.fly.get(),
            "noclip": self.noclip.get()
        }
        try:
            SETTINGS_FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")
            self.status.set("Settings saved on this computer")
        except Exception as exc:
            self.status.set(f"Could not save settings: {exc}")

    def on_close(self):
        self.save_settings()
        self.destroy()

    def show_page(self, name):
        for page in self.pages.values():
            page.pack_forget()
        self.pages[name].pack(fill="both", expand=True)
        self.status.set(f"{name} panel — local simulator only")
        self.refresh_sim()

    def card(self, parent, title, description=""):
        box = tk.Frame(parent, bg=PANEL, highlightthickness=1, highlightbackground="#432565")
        box.pack(fill="x", padx=12, pady=7)
        tk.Label(box, text=title, bg=PANEL, fg=TEXT,
                 font=("Segoe UI", 11, "bold")).pack(anchor="w", padx=14, pady=(10,3))
        if description:
            tk.Label(box, text=description, bg=PANEL, fg=MUTED,
                     font=("Segoe UI", 9), wraplength=700, justify="left"
                     ).pack(anchor="w", padx=14, pady=(0,10))
        return box

    def build_simulator(self):
        p = self.pages["Simulator"]
        self.card(p, "Local movement simulator",
                  "Use the arrow keys or the buttons to move the purple marker. Speed changes how far each local step moves.")
        self.canvas = tk.Canvas(p, bg="#171126", height=330, highlightthickness=1,
                                highlightbackground="#553078")
        self.canvas.pack(fill="both", expand=True, padx=12, pady=8)
        controls = tk.Frame(p, bg=BG)
        controls.pack(pady=8)
        for label, dx, dy in [("↑",0,-1), ("←",-1,0), ("↓",0,1), ("→",1,0)]:
            tk.Button(controls, text=label, command=lambda x=dx,y=dy:self.move_player(x,y),
                      bg=PANEL2, fg=TEXT, activebackground=PURPLE,
                      relief="flat", width=5, pady=7).pack(side="left", padx=4)
        tk.Button(controls, text="Reset position", command=self.reset_player,
                  bg=PURPLE, fg="white", activebackground=PINK,
                  relief="flat", padx=12, pady=7).pack(side="left", padx=12)

    def refresh_sim(self):
        if not hasattr(self, "canvas"):
            return
        c = self.canvas
        c.delete("all")
        w = max(c.winfo_width(), 500)
        h = max(c.winfo_height(), 250)
        for x in range(0, w, 40):
            c.create_line(x, 0, x, h, fill="#2b2040")
        for y in range(0, h, 40):
            c.create_line(0, y, w, y, fill="#2b2040")
        c.create_text(16, 14, anchor="nw", text="LOCAL TEST AREA", fill=MUTED,
                      font=("Segoe UI", 9, "bold"))
        if self.markers.get():
            for x, y, name in [(100,90,"Marker A"),(w-100, h-90,"Marker B")]:
                c.create_rectangle(x-9,y-9,x+9,y+9,outline=PINK,width=2)
                c.create_text(x,y+18,text=name,fill=PINK,font=("Segoe UI",8))
        r = 12
        c.create_oval(self.player_x-r,self.player_y-r,self.player_x+r,self.player_y+r,
                      fill=PURPLE, outline="#f0abfc", width=2)
        if self.esp.get():
            c.create_rectangle(self.player_x-22,self.player_y-22,
                               self.player_x+22,self.player_y+22,
                               outline=GREEN, width=2)
        if self.labels.get():
            c.create_text(self.player_x,self.player_y-30,text="DEMO PLAYER",
                          fill=TEXT,font=("Segoe UI",8,"bold"))
        c.create_text(16,h-16,anchor="sw",
                      text=f"X: {self.player_x}   Y: {self.player_y}   Step: {self.speed.get():.0f}",
                      fill=MUTED,font=("Segoe UI",9))

    def move_player(self, dx, dy):
        step = max(2, int(self.speed.get()) * 3)
        w = max(self.canvas.winfo_width(), 500)
        h = max(self.canvas.winfo_height(), 250)
        self.player_x = max(24, min(w-24, self.player_x + dx*step))
        self.player_y = max(24, min(h-24, self.player_y + dy*step))
        self.refresh_sim()
        self.status.set("Moved demo marker in local simulator")

    def reset_player(self):
        self.player_x, self.player_y = 250, 190
        self.refresh_sim()
        self.status.set("Demo marker reset")

    def add_check(self, parent, text, var):
        row = tk.Frame(parent, bg=PANEL, highlightthickness=1, highlightbackground="#432565")
        row.pack(fill="x", padx=12, pady=6)
        tk.Label(row, text=text, bg=PANEL, fg=TEXT,
                 font=("Segoe UI", 10)).pack(side="left", padx=14, pady=11)
        tk.Checkbutton(row, text="Enabled", variable=var, command=self.refresh_sim,
                       bg=PANEL, fg=PURPLE, selectcolor=PANEL2,
                       activebackground=PANEL, activeforeground=PINK,
                       font=("Segoe UI", 9, "bold")).pack(side="right", padx=14)

    def build_esp(self):
        p = self.pages["ESP"]
        self.card(p, "Visual options for the built-in simulator",
                  "These options draw markers on the simulator canvas only; they do not reveal players or objects in ROB RUN.")
        self.add_check(p, "Player outline", self.esp)
        self.add_check(p, "Test markers", self.markers)
        self.add_check(p, "Demo player label and coordinates", self.labels)

    def build_movement(self):
        p = self.pages["Movement"]
        self.card(p, "Movement tuning",
                  "Adjust the local simulator's movement step and jump preview value. These settings do not change game movement.")
        self.slider(p, "Simulator step speed", self.speed, 1, 10)
        self.slider(p, "Jump preview strength", self.jump, 1, 10)
        self.add_check(p, "Fly preview indicator", self.fly)
        self.add_check(p, "Noclip preview indicator", self.noclip)
        self.card(p, "Preview status", "Fly and Noclip are visual preview toggles only; there is no game integration.")

    def slider(self, parent, label, var, low, high):
        box = self.card(parent, label)
        scale = tk.Scale(box, from_=low, to=high, orient="horizontal", variable=var,
                         command=lambda _v:self.refresh_sim(), bg=PANEL, fg=TEXT,
                         troughcolor=PANEL2, activebackground=PURPLE,
                         highlightthickness=0, length=500)
        scale.pack(anchor="w", padx=12, pady=(0,8))

    def build_teleport(self):
        p = self.pages["Teleport"]
        self.card(p, "Local test waypoints",
                  "Teleport buttons move the demo marker around the built-in test area only.")
        for label, x, y in [("Waypoint A",100,90),("Waypoint B",650,250),("Center",250,190)]:
            row = tk.Frame(p, bg=PANEL)
            row.pack(fill="x", padx=12, pady=6)
            tk.Label(row, text=label, bg=PANEL, fg=TEXT).pack(side="left", padx=14, pady=12)
            tk.Button(row, text="Go", command=lambda a=x,b=y:self.teleport(a,b),
                      bg=PURPLE, fg="white", relief="flat", padx=18).pack(side="right", padx=12)

    def teleport(self, x, y):
        w = max(self.canvas.winfo_width(), 500)
        h = max(self.canvas.winfo_height(), 250)
        self.player_x = max(24, min(w-24, x))
        self.player_y = max(24, min(h-24, y))
        self.show_page("Simulator")
        self.status.set("Demo marker moved to local waypoint")

    def build_settings(self):
        p = self.pages["Settings"]
        self.card(p, "Settings", "Save your interface preferences locally on this computer.")
        tk.Button(p, text="Save settings", command=self.save_settings,
                  bg=PURPLE, fg="white", activebackground=PINK,
                  relief="flat", padx=18, pady=10).pack(anchor="w", padx=14, pady=10)
        tk.Button(p, text="Reset demo position", command=self.reset_player,
                  bg=PANEL2, fg=TEXT, activebackground=PURPLE,
                  relief="flat", padx=18, pady=10).pack(anchor="w", padx=14, pady=4)
        self.card(p, "About", "Version 2. Standalone UI and local simulator. No game process access, injection, automation, or anti-cheat bypass.")

if __name__ == "__main__":
    App().mainloop()
