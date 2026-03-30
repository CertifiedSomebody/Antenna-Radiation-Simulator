"""
============================================================
Dark Theme Configuration
============================================================

Defines the dark theme styling for the Antenna Simulator.

Includes:
- UI colors
- Typography
- Plot styling
- Global theme application

Designed for consistency across entire application.

Author: Antenna Radiation Simulator
"""

import customtkinter as ctk

# ============================================================
# Theme Configuration
# ============================================================

DARK_THEME = {
    # --------------------------------------------------------
    # Core Colors
    # --------------------------------------------------------
    "bg_color": "#121212",
    "panel_color": "#1E1E1E",
    "accent_color": "#4CAF50",
    "text_color": "#FFFFFF",
    "secondary_text": "#B0B0B0",

    # --------------------------------------------------------
    # Controls
    # --------------------------------------------------------
    "button_color": "#2A2A2A",
    "button_hover": "#3A3A3A",
    "slider_color": "#4CAF50",
    "switch_color": "#4CAF50",

    # --------------------------------------------------------
    # Plot Colors
    # --------------------------------------------------------
    "plot_bg": "#121212",
    "plot_grid": "#2A2A2A",
    "plot_line": "#4CAF50",
    "plot_secondary": "#2196F3",

    # --------------------------------------------------------
    # Status Colors
    # --------------------------------------------------------
    "success": "#4CAF50",
    "warning": "#FFC107",
    "error": "#F44336",
}

# ============================================================
# Typography
# ============================================================

FONTS = {
    "title": ("Segoe UI", 18, "bold"),
    "heading": ("Segoe UI", 14, "bold"),
    "body": ("Segoe UI", 12),
    "small": ("Segoe UI", 10),
}

# ============================================================
# Theme Application
# ============================================================

def apply_dark_theme():
    """
    Apply global dark theme using CustomTkinter
    """
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("dark-blue")  # base theme

    return DARK_THEME


# ============================================================
# Plot Styling
# ============================================================

def apply_plot_theme(ax):
    """
    Apply dark styling to matplotlib axis
    """

    colors = DARK_THEME

    ax.set_facecolor(colors["plot_bg"])

    # Grid styling
    ax.grid(color=colors["plot_grid"], linestyle="--", linewidth=0.5)

    # Tick colors
    ax.tick_params(colors=colors["secondary_text"])

    # Title color
    if ax.title:
        ax.title.set_color(colors["text_color"])

    # Spines (for cartesian)
    for spine in ax.spines.values():
        spine.set_color(colors["plot_grid"])


# ============================================================
# Helper Accessors
# ============================================================

def get_color(key, default=None):
    return DARK_THEME.get(key, default)


def get_font(key, default=None):
    return FONTS.get(key, default)


# ============================================================
# Debug
# ============================================================

if __name__ == "__main__":
    print("Dark theme loaded successfully.")