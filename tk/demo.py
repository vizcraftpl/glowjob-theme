"""The GlowJob ttk theme's widgets.   Run:  python tk/demo.py   (needs numpy + Pillow for rounded corners)"""
import sys
import tkinter as tk
from pathlib import Path
from tkinter import ttk

sys.path.insert(0, str(Path(__file__).resolve().parent))
import glowjob_ttk  # noqa: E402

glowjob_ttk.enable_dpi_awareness()
root = tk.Tk()
root.title("GlowJob ttk theme")
glowjob_ttk.set_theme(root)

f = ttk.Frame(root, padding=16)
f.pack(fill="both", expand=True)
head = ttk.Frame(f)
head.grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 10))
for text, colour in (("Glow", glowjob_ttk.COLORS["gold"]), ("Job", glowjob_ttk.COLORS["pinkSoft"])):
    ttk.Label(head, text=text, foreground=colour, font=("Segoe UI Variable Display", 20, "bold")).pack(side="left")

card = ttk.LabelFrame(f, text=" Settings ", padding=(12, 8))
card.grid(row=1, column=0, sticky="nsew", padx=(0, 12))
ttk.Label(card, text="Name").grid(row=0, column=0, sticky="w", pady=4)
ttk.Entry(card, width=24).grid(row=0, column=1, sticky="ew", pady=4)
ttk.Label(card, text="Size").grid(row=1, column=0, sticky="w", pady=4)
cb = ttk.Combobox(card, values=("512", "768", "1024"), state="readonly", width=10)
cb.set("768")
cb.grid(row=1, column=1, sticky="w", pady=4)
ttk.Label(card, text="Strength").grid(row=2, column=0, sticky="w", pady=4)
ttk.Scale(card, from_=0, to=1, value=0.6).grid(row=2, column=1, sticky="ew", pady=4)
mode = tk.StringVar(value="a")
for i, (v, t) in enumerate((("a", "Relight"), ("b", "New background"))):
    ttk.Radiobutton(card, text=t, value=v, variable=mode).grid(row=3 + i, column=0, columnspan=2, sticky="w")
up, npu = tk.BooleanVar(root, True), tk.BooleanVar(root, True)
ttk.Checkbutton(card, text="Upscale 2×", variable=up).grid(row=5, column=0, columnspan=2, sticky="w", pady=(4, 0))
ttk.Checkbutton(card, text="Use the NPU", style="Switch.TCheckbutton", variable=npu).grid(
    row=6, column=0, columnspan=2, sticky="w")

right = ttk.LabelFrame(f, text=" Files ", padding=(12, 8))
right.grid(row=1, column=1, sticky="nsew")
tree = ttk.Treeview(right, show="tree", height=6)
for n in ("IMG_0001.jpg", "IMG_0002.jpg", "IMG_0003.jpg", "portrait.png"):
    tree.insert("", "end", text=n)
tree.pack(fill="both", expand=True)
pb = ttk.Progressbar(right, value=65)
pb.pack(fill="x", pady=(10, 0))

act = ttk.Frame(f)
act.grid(row=2, column=0, columnspan=2, sticky="ew", pady=(12, 0))
ttk.Button(act, text="Open…").pack(side="left")
ttk.Button(act, text="Cancel", state="disabled").pack(side="left", padx=8)
ttk.Button(act, text="▶  Process", style="Accent.TButton").pack(side="right")

if "--shot" in sys.argv:   # used by the repo's tests: save a screenshot and quit
    def shot():
        from PIL import ImageGrab
        root.update()
        x, y, w, h = root.winfo_rootx(), root.winfo_rooty(), root.winfo_width(), root.winfo_height()
        ImageGrab.grab((x, y, x + w, y + h), all_screens=True).save(sys.argv[sys.argv.index("--shot") + 1])
        root.destroy()
    root.after(1500, shot)
root.mainloop()
