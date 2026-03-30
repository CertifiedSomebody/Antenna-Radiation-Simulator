"""
============================================================
Plot Panel - Visualization Canvas
============================================================

Handles rendering of radiation patterns inside GUI.

Features:
- Embedded Matplotlib canvas
- Polar + Cartesian plots
- Real-time updates
- Export support (future-ready)

Author: Antenna Radiation Simulator
"""

import customtkinter as ctk
import numpy as np

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

# ============================================================
# Plot Panel Class
# ============================================================

class PlotPanel(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        self.plot_mode = "polar"  # default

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
        # Create figure
        self.figure = Figure(figsize=(6, 6), dpi=100)

        # Default axis (polar)
        self.ax = self.figure.add_subplot(111, projection="polar")

        self.ax.set_title("Radiation Pattern")

        # Embed into Tkinter
        self.canvas = FigureCanvasTkAgg(self.figure, master=self)
        self.canvas_widget = self.canvas.get_tk_widget()

        self.canvas_widget.grid(row=0, column=0, sticky="nsew")

        self.canvas.draw()

    # ========================================================
    # Plot Update
    # ========================================================

    def update_plot(self, theta, pattern, title="Radiation Pattern"):
        """
        Update plot with new data
        """

        self.ax.clear()

        if self.plot_mode == "polar":
            self._plot_polar(theta, pattern, title)

        elif self.plot_mode == "cartesian":
            self._plot_cartesian(theta, pattern, title)

        self.canvas.draw()

    # ========================================================
    # Polar Plot
    # ========================================================

    def _plot_polar(self, theta, pattern, title):
        self.ax = self.figure.add_subplot(111, projection="polar")

        self.ax.plot(theta, pattern, linewidth=2)

        self.ax.set_title(title)
        self.ax.grid(True)

    # ========================================================
    # Cartesian Plot
    # ========================================================

    def _plot_cartesian(self, theta, pattern, title):
        self.ax = self.figure.add_subplot(111)

        self.ax.plot(theta, pattern, linewidth=2)

        self.ax.set_title(title)
        self.ax.set_xlabel("Angle (rad)")
        self.ax.set_ylabel("Magnitude")

        self.ax.grid(True)

    # ========================================================
    # Mode Switching
    # ========================================================

    def set_mode(self, mode):
        """
        Switch between plot modes
        """
        if mode not in ["polar", "cartesian"]:
            return

        self.plot_mode = mode

    # ========================================================
    # Clear Plot
    # ========================================================

    def clear(self):
        self.ax.clear()
        self.canvas.draw()

    # ========================================================
    # Export Plot (future-ready)
    # ========================================================

    def save_plot(self, path="output.png", dpi=300):
        try:
            self.figure.savefig(path, dpi=dpi)
            print(f"[PLOT] Saved to {path}")
        except Exception as e:
            print(f"[ERROR] Failed to save plot: {e}")