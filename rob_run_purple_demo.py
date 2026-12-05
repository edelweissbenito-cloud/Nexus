"""
ROB RUN - Purple Mod Menu (visual demo)
Standalone UI prototype only. It does NOT attach to, read, modify, or interact with ROB RUN.
All switches are local visual demo controls.
"""
import tkinter as tk
from tkinter import ttk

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
        self.resizable(True, True)

        self.style = ttk.Style(self)
        self.style.theme_use("clam")
        self.style.configure("TNotebook", background=BG, borderwidth=0)
        self.style.configure("TNotebook.Tab", background=PANEL2, foreground=TEXT,
                             padding=(18, 10), borderwidth=0)
        self.style.map("TNotebook.Tab", background=[("selected", PURPLE)],
                       foreground=[("selected", "#ffffff")])

        header = tk.Frame(self, bg=BG)
        header.pack(fill="x", padx=24, pady=(20, 10))
        tk.Label(header, text="ROB RUN", bg=BG, fg=TEXT,
                 font=("Segoe UI", 22, "bold")).pack(side="left")
        tk.Label(header, text="PURPLE MOD MENU  /  VISUAL DEMO",
                 bg=BG, fg=PINK, font=("Segoe UI", 9, "bold")).pack(side="left", padx=14, pady=(9,0))

        self.status = tk.Label(self, text="● DEMO MODE  —  No connection to game",
                               bg=PANEL, fg=GREEN, anchor="w", padx=14, pady=9,
                               font=("Segoe UI", 9, "bold"))
        self.status.pack(fill="x", padx=24, pady=(0, 14))

        self.tabs = ttk.Notebook(self)
        self.tabs.pack(fill="both", expand=True, padx=24, pady=(0, 12))
        self.pages = {}
        for name in ("Overview", "ESP", "Movement", "Teleport", "Player Info"):
            page = tk.Frame(self.tabs, bg=BG)
            self.tabs.add(page, text=name)
            self.pages[name] = page

        self.add_overview()
        self.add_switches("ESP", [
            ("Player highlight (visual demo)", "Highlights"),
            ("Object markers (visual demo)", "Markers"),
            ("Distance labels (visual demo)", "Distances"),
        ])
        self.add_switches("Movement", [
            ("Speed control (demo only)", "Speed"),
            ("Jump control (demo only)", "Jump"),
            ("Fly preview (demo only)", "Fly"),
            ("Noclip preview (demo only)", "Noclip"),
        ])
        self.add_switches("Teleport", [
            ("Waypoint A (placeholder)", "Waypoint A"),
            ("Waypoint B (placeholder)", "Waypoint B"),
            ("Safe zone (placeholder)", "Safe zone"),
        ])
        self.add_player_info()

        footer = tk.Label(self,
            text="Standalone interface prototype • Toggles only change this window",
            bg=BG, fg=MUTED, font=("Segoe UI", 8))
        footer.pack(pady=(0, 12))

    def card(self, parent, title, subtitle=None):
        box = tk.Frame(parent, bg=PANEL, highlightthickness=1,
                       highlightbackground="#432565")
        box.pack(fill="x", padx=18, pady=9)
        tk.Label(box, text=title, bg=PANEL, fg=TEXT,
                 font=("Segoe UI", 12, "bold")).pack(anchor="w", padx=16, pady=(13, 3))
        if subtitle:
            tk.Label(box, text=subtitle, bg=PANEL, fg=MUTED,
                     font=("Segoe UI", 9), wraplength=620, justify="left").pack(
                         anchor="w", padx=16, pady=(0, 13))
        return box

    def add_overview(self):
        p = self.pages["Overview"]
        self.card(p, "Welcome back", "Purple interface prototype for ROB RUN. This is a standalone UI mockup.")
        self.card(p, "Available panels", "ESP • Movement • Teleport • Player Info")
        self.card(p, "Safety notice", "This demo does not connect to the game, inspect game memory, inject code, automate input, or bypass Easy Anti-Cheat.")

    def add_switches(self, page_name, items):
        p = self.pages[page_name]
        tk.Label(p, text=page_name.upper(), bg=BG, fg=PINK,
                 font=("Segoe UI", 15, "bold")).pack(anchor="w", padx=20, pady=(18, 8))
        for label, key in items:
            row = tk.Frame(p, bg=PANEL, highlightthickness=1, highlightbackground="#432565")
            row.pack(fill="x", padx=18, pady=6)
            tk.Label(row, text=label, bg=PANEL, fg=TEXT,
                     font=("Segoe UI", 10)).pack(side="left", padx=14, pady=12)
            var = tk.BooleanVar(value=False)
            toggle = tk.Checkbutton(row, text="ON", variable=var, onvalue=True, offvalue=False,
                                    bg=PANEL, fg=PURPLE, selectcolor=PANEL2,
                                    activebackground=PANEL, activeforeground=PINK,
                                    font=("Segoe UI", 9, "bold"), cursor="hand2")
            toggle.pack(side="right", padx=14)

    def add_player_info(self):
        p = self.pages["Player Info"]
        self.card(p, "Player information", "Example display fields for a future authorized test environment.")
        for label, value in [("Player", "Demo Player"), ("Status", "Offline / Not connected"),
                             ("Coordinates", "X: —   Y: —   Z: —"), ("Session", "Local UI preview")]:
            row = tk.Frame(p, bg=PANEL2)
            row.pack(fill="x", padx=18, pady=5)
            tk.Label(row, text=label, bg=PANEL2, fg=MUTED,
                     font=("Segoe UI", 9)).pack(side="left", padx=14, pady=10)
            tk.Label(row, text=value, bg=PANEL2, fg=TEXT,
                     font=("Segoe UI", 9, "bold")).pack(side="right", padx=14)

if __name__ == "__main__":
    ModMenu().mainloop()
