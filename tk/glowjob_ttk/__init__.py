"""GlowJob theme for Tkinter / ttk: the GlowJob PC app's look.

    import tkinter as tk, glowjob_ttk
    root = tk.Tk()
    glowjob_ttk.set_theme(root)

Based on the Sun Valley ttk theme by rdbende (MIT, see NOTICE), recoloured and with rounder corners redrawn at the
display's scale. Needs Tk 8.6+, numpy and Pillow (for the rounded corners; without them the theme still works with
Sun Valley's small corners). Extra styles: Accent.TButton (pink), Card.TFrame, Switch.TCheckbutton,
Toggle.TButton.
"""
from pathlib import Path
from tkinter import ttk

HERE = Path(__file__).resolve().parent
TCL = HERE / "tcl" / "sv.tcl"
THEME = "glowjob-dark"

# the palette (tokens.json), for your own canvases and tk widgets
BG = "#150A23"   # the ttk theme's window background (its sprites are drawn on it)
COLORS = {"bg": BG, "deep": "#0B0218", "panel": "#1E0A36", "panelHi": "#2A1248", "cardSel": "#3A0F4E",
          "line": "#3A1F5C", "border": "#5A2F86", "pink": "#FF2EA6", "pinkSoft": "#FF5EC4", "gold": "#FFD15C",
          "purple": "#8F2BFF", "violet": "#B94DFF", "text": "#F6EEFF", "muted": "#B9A3D6", "dim": "#5E4A78",
          "ok": "#6CFFC0", "err": "#FF5470"}
NEON = ("#8F2BFF", "#FF2EA6", "#FFD15C")   # gradient stops, left to right


def scale_of(root) -> float:
    """Display scale: 1.0 at 100 %, 2.0 at 200 % (with a DPI-aware process)."""
    return max(1.0, root.winfo_fpixels("1i") / 96)


def set_theme(root, rounded: bool = True) -> None:
    """Loads (once) and switches to the GlowJob theme. rounded=False keeps Sun Valley's 4-5 px corners."""
    style = ttk.Style(root)
    if not getattr(root, "_glowjob_ttk_loaded", False):
        scale = scale_of(root)
        rounding = None
        if rounded:
            try:
                from . import rounding   # numpy + Pillow
                rounding.prepare(root, scale)
            except ImportError:
                rounding = None
        root.tk.call("source", str(TCL))
        style.theme_use(THEME)
        if rounding is not None:
            try:
                rounding.apply(root, scale)
            except Exception as e:   # the theme still works, with Sun Valley's small corners
                print(f"[glowjob_ttk] rounded corners not applied: {e}")
        root._glowjob_ttk_loaded = True
    else:
        style.theme_use(THEME)
    root.configure(background=BG)


def enable_dpi_awareness() -> None:
    """Windows: call before tk.Tk() so the theme is drawn sharp at 125-200 % (otherwise Windows scales a blurry
    100 % window)."""
    try:
        import ctypes
        ctypes.windll.shcore.SetProcessDpiAwareness(2)
    except Exception:
        pass
