"""
============================================================
GUI Package - Antenna Simulation Interface
============================================================

This package contains all graphical user interface components
for the Antenna Radiation Simulator.

Structure:
----------
- panels   : Main UI panels (control, plot, settings)
- widgets  : Reusable UI components (sliders, dropdowns, etc.)
- themes   : Theme configurations (dark, light)
- main_window : Application entry GUI

Usage:
------
    from antenna_sim.gui import MainWindow

    app = MainWindow()
    app.run()

Design Goals:
-------------
- Modular UI components
- Clean separation of concerns
- Reusable widgets
- Theme-aware rendering

Author: Antenna Radiation Simulator
"""

# ============================================================
# Versioning
# ============================================================

__version__ = "1.0.0"

# ============================================================
# Main Window Export
# ============================================================

from .main_window import MainWindow

# ============================================================
# Panels
# ============================================================

from .panels.control_panel import ControlPanel
from .panels.plot_panel import PlotPanel
from .panels.settings_panel import SettingsPanel

# ============================================================
# Widgets
# ============================================================

from .widgets.dropdowns import (
    BaseDropdown,
    AntennaDropdown,
    PlotModeDropdown,
    ScaleDropdown,
)

from .widgets.sliders import (
    BaseSlider,
    GainSlider,
    BeamAngleSlider,
    ElementsSlider,
    SpacingSlider,
)

from .widgets.live_plot_canvas import LivePlotCanvas

# ============================================================
# Themes
# ============================================================

from .themes.dark_theme import apply_dark_theme
from .themes.light_theme import apply_light_theme

# ============================================================
# Public API
# ============================================================

__all__ = [
    # Main Window
    "MainWindow",

    # Panels
    "ControlPanel",
    "PlotPanel",
    "SettingsPanel",

    # Widgets
    "BaseDropdown",
    "AntennaDropdown",
    "PlotModeDropdown",
    "ScaleDropdown",

    "BaseSlider",
    "GainSlider",
    "BeamAngleSlider",
    "ElementsSlider",
    "SpacingSlider",

    "LivePlotCanvas",

    # Themes
    "apply_dark_theme",
    "apply_light_theme",
]

# ============================================================
# Initialization Hook
# ============================================================

def _init_gui():
    """
    Internal GUI initialization.

    Future use:
    - preload themes
    - register custom widgets
    - configure UI scaling
    """
    pass


_init_gui()

# ============================================================
# Debug Helper
# ============================================================

def _debug_info():
    return {
        "version": __version__,
        "components": __all__,
    }