"""
============================================================
Main Window - Antenna Radiation Simulator GUI
============================================================

This is the main application window that integrates:
- Control Panel
- Settings Panel
- Plot Panel (Live)

Connects GUI to simulation core.

Author: Antenna Radiation Simulator
"""

import customtkinter as ctk
import numpy as np

# Panels
from .panels.control_panel import ControlPanel
from .panels.settings_panel import SettingsPanel
from .panels.plot_panel import PlotPanel

# Optional: use live canvas instead of static
from .widgets.live_plot_canvas import LivePlotCanvas

# Core simulation
from antenna_sim.core.radiation import compute_radiation_pattern

# Themes
from .themes.dark_theme import apply_dark_theme
from .themes.light_theme import apply_light_theme


# ============================================================
# Main Window Class
# ============================================================

class MainWindow(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Window config
        self.title("Antenna Radiation Pattern Simulator")
        self.geometry("1200x700")

        # Apply default theme
        apply_dark_theme()

        # State holders
        self.control_state = {}
        self.settings_state = {}

        # Build UI
        self._build_layout()

        # Initial simulation
        self._run_simulation()

    # ========================================================
    # Layout
    # ========================================================

    def _build_layout(self):
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Left side (controls)
        self.sidebar = ctk.CTkFrame(self, width=300)
        self.sidebar.grid(row=0, column=0, sticky="ns")

        self.sidebar.grid_rowconfigure(0, weight=1)
        self.sidebar.grid_rowconfigure(1, weight=1)

        # Control Panel
        self.control_panel = ControlPanel(
            self.sidebar,
            on_update_callback=self._on_control_update
        )
        self.control_panel.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)

        # Settings Panel
        self.settings_panel = SettingsPanel(
            self.sidebar,
            on_update_callback=self._on_settings_update
        )
        self.settings_panel.grid(row=1, column=0, sticky="nsew", padx=5, pady=5)

        # Right side (plot)
        self.plot_container = ctk.CTkFrame(self)
        self.plot_container.grid(row=0, column=1, sticky="nsew")

        self.plot_container.grid_rowconfigure(0, weight=1)
        self.plot_container.grid_columnconfigure(0, weight=1)

        # Use LivePlotCanvas (better experience)
        self.plot_panel = LivePlotCanvas(self.plot_container)
        self.plot_panel.grid(row=0, column=0, sticky="nsew")

    # ========================================================
    # Event Handlers
    # ========================================================

    def _on_control_update(self, state):
        self.control_state = state
        if self._is_live_update():
            self._run_simulation()

    def _on_settings_update(self, state):
        self.settings_state = state

        # Apply theme
        if state.get("theme") == "light":
            apply_light_theme()
        else:
            apply_dark_theme()

        # Change plot mode
        self.plot_panel.set_mode(state.get("plot_mode", "polar"))

        if self._is_live_update():
            self._run_simulation()

    # ========================================================
    # Helpers
    # ========================================================

    def _is_live_update(self):
        return self.settings_state.get("live_update", True)

    # ========================================================
    # Simulation Pipeline
    # ========================================================

    def _run_simulation(self):
        try:
            # Merge states
            params = {**self.control_state, **self.settings_state}

            # Compute radiation pattern
            data = compute_radiation_pattern(
                antenna_type=params.get("antenna", "dipole"),
                frequency=params.get("frequency", 2.4e9),
                gain=params.get("gain", 1.0),
                steering_angle_deg=params.get("beam_angle", 0),
                array_enabled=params.get("array_enabled", False),
                elements=params.get("elements", 8),
                spacing=params.get("spacing", 0.5),
                scale=params.get("scale", "linear"),
                resolution=1000,
            )

            theta = data["theta"]
            pattern = data["pattern"]

            # Update plot
            self.plot_panel.update_plot(theta, pattern)

        except Exception as e:
            print(f"[ERROR] Simulation failed: {e}")

    # ========================================================
    # Run App
    # ========================================================

    def run(self):
        self.mainloop()


# ============================================================
# Entry Point
# ============================================================

if __name__ == "__main__":
    app = MainWindow()
    app.run()