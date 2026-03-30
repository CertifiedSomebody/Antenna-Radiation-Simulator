"""
============================================================
Live Plot Canvas - High Performance Plot Widget (FIXED)
============================================================
"""

import time
import numpy as np
import customtkinter as ctk

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure


class LivePlotCanvas(ctk.CTkFrame):

    def __init__(
        self,
        master,
        mode="polar",
        update_interval=0.05,
        **kwargs
    ):
        # Initialize attributes FIRST (prevents crash)
        self.mode = mode
        self.update_interval = update_interval
        self.last_update_time = 0

        self.theta = np.array([])      # safe default
        self.pattern = np.array([])    # safe default

        super().__init__(master, **kwargs)

        self._build_ui()
        self._init_plot()

    # ========================================================
    # UI Setup
    # ========================================================

    def _build_ui(self):
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

    # ========================================================
    # Plot Initialization
    # ========================================================

    def _init_plot(self):
        self.figure = Figure(figsize=(6, 6), dpi=100)

        if self.mode == "polar":
            self.ax = self.figure.add_subplot(111, projection="polar")
        else:
            self.ax = self.figure.add_subplot(111)

        self.line, = self.ax.plot([], [], linewidth=2)

        self.ax.set_title("Live Radiation Pattern")
        self.ax.grid(True)

        self.canvas = FigureCanvasTkAgg(self.figure, master=self)
        self.canvas_widget = self.canvas.get_tk_widget()
        self.canvas_widget.grid(row=0, column=0, sticky="nsew")

        self.canvas.draw()

    # ========================================================
    # Update Plot (THROTTLED)
    # ========================================================

    def update_plot(self, theta, pattern):
        current_time = time.time()

        if current_time - self.last_update_time < self.update_interval:
            return

        self.last_update_time = current_time

        self.theta = np.asarray(theta)
        self.pattern = np.asarray(pattern)

        self._draw()

    # ========================================================
    # Internal Draw (SAFE)
    # ========================================================

    def _draw(self, *args, **kwargs):
        """
        Accept *args, **kwargs to avoid CTkFrame call crashes
        """

        if self.theta is None or self.pattern is None:
            return

        if len(self.theta) == 0 or len(self.pattern) == 0:
            return

        self.line.set_data(self.theta, self.pattern)

        if self.mode == "polar":
            max_val = np.max(self.pattern) if np.max(self.pattern) > 0 else 1
            self.ax.set_ylim(0, max_val * 1.1)
        else:
            self.ax.set_xlim(np.min(self.theta), np.max(self.theta))
            self.ax.set_ylim(np.min(self.pattern), np.max(self.pattern))

        self.canvas.draw_idle()

    # ========================================================
    # Mode Switching
    # ========================================================

    def set_mode(self, mode):
        if mode not in ["polar", "cartesian"]:
            return

        self.mode = mode

        self.figure.clf()

        if mode == "polar":
            self.ax = self.figure.add_subplot(111, projection="polar")
        else:
            self.ax = self.figure.add_subplot(111)

        self.line, = self.ax.plot([], [], linewidth=2)

        self.ax.set_title("Live Radiation Pattern")
        self.ax.grid(True)

        self.canvas.draw()

    # ========================================================
    # Clear Plot
    # ========================================================

    def clear(self):
        self.line.set_data([], [])
        self.canvas.draw()

    # ========================================================
    # Force Update (bypass throttle)
    # ========================================================

    def force_update(self, theta, pattern):
        self.theta = np.asarray(theta)
        self.pattern = np.asarray(pattern)
        self._draw()

    # ========================================================
    # Export Plot
    # ========================================================

    def save(self, path="live_plot.png", dpi=300):
        try:
            self.figure.savefig(path, dpi=dpi)
            print(f"[LIVE PLOT] Saved to {path}")
        except Exception as e:
            print(f"[ERROR] Save failed: {e}")


# ============================================================
# Debug
# ============================================================

if __name__ == "__main__":
    import random

    app = ctk.CTk()

    canvas = LivePlotCanvas(app)
    canvas.pack(fill="both", expand=True)

    theta = np.linspace(0, 2 * np.pi, 1000)

    def animate():
        pattern = np.abs(np.sin(theta + random.random()))
        canvas.update_plot(theta, pattern)
        app.after(50, animate)

    animate()
    app.mainloop()