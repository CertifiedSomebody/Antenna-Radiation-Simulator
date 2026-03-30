"""
============================================================
Light Theme Configuration
============================================================

Defines the light theme styling for the Antenna Simulator.

Includes:
- UI colors
- Typography
- Plot styling
- Global theme application

Designed to mirror dark_theme for seamless switching.

Author: Antenna Radiation Simulator
"""

import customtkinter as ctk

# ============================================================
# Theme Configuration
# ============================================================

LIGHT_THEME = {
    # --------------------------------------------------------
    # Core Colors
    # --------------------------------------------------------
    "bg_color": "#F5F5F5",
    "panel_color": "#FFFFFF",
    "accent_color": "#1976D2",
    "text_color": "#000000",
    "secondary_text": "#555555",

    # --------------------------------------------------------
    # Controls
    # --------------------------------------------------------
    "button_color": "#E0E0E0",
    "button_hover": "#D5D5D5",
    "slider_color": "#1976D2",
    "switch_color": "#1976D2",

    # --------------------------------------------------------
    # Plot Colors
    # --------------------------------------------------------
    "plot_bg": "#FFFFFF",
    "plot_grid": "#DDDDDD",
    "plot_line": "#1976D2",
    "plot_secondary": "#D32F2F",

    # --------------------------------------------------------
    # Status Colors
    # --------------------------------------------------------
    "success": "#388E3C",
    "warning": "#FBC02D",
    "error": "#D32F2F",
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

def apply_light_theme():
    """
    Apply global light theme using CustomTkinter
    """
    ctk.set_appearance_mode("light")
    ctk.set_default_color_theme("blue")  # base theme

    return LIGHT_THEME


# ============================================================
# Plot Styling
# ============================================================

def apply_plot_theme(ax):
    """
    Apply light styling to matplotlib axis
    """

    colors = LIGHT_THEME

    ax.set_facecolor(colors["plot_bg"])

    # Grid styling
    ax.grid(color=colors["plot_grid"], linestyle="--", linewidth=0.5)

    # Tick colors
    ax.tick_params(colors=colors["secondary_text"])

    # Title color
    if ax.title:
        ax.title.set_color(colors["text_color"])

    # Spines (cartesian)
    for spine in ax.spines.values():
        spine.set_color(colors["plot_grid"])


# ============================================================
# Helper Accessors
# ============================================================

def get_color(key, default=None):
    return LIGHT_THEME.get(key, default)


def get_font(key, default=None):
    return FONTS.get(key, default)


# ============================================================
# Debug
# ============================================================

if __name__ == "__main__":
    print("Light theme loaded successfully.")