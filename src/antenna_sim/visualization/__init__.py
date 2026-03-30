"""
============================================================
Visualization Module (FINAL)
============================================================

Exports all visualization utilities for:
- Cartesian plots
- Polar plots
- 3D surface plots
- Colormap utilities

Author: Antenna Radiation Simulator
"""

# ============================================================
# Cartesian Plots
# ============================================================

from .cartesian_plot import (
    plot_radiation_pattern,
    plot_gain,
    plot_comparison,
)

# ============================================================
# Polar Plots
# ============================================================

from .polar_plot import (
    plot_polar_pattern,
    plot_polar_gain,
    plot_polar_comparison,
    plot_polar_filled,
)

# ============================================================
# 3D Visualization
# ============================================================

from .surface_3d import (
    plot_surface_3d,
    plot_scatter_3d,
    spherical_to_cartesian,
)

# ============================================================
# Colormap Utilities
# ============================================================

from .colormap import (
    normalize_data,
    apply_colormap,
    generate_heatmap,
    scalar_to_color,
    plot_colormap,
)

# ============================================================
# Public API
# ============================================================

__all__ = [
    # Cartesian
    "plot_radiation_pattern",
    "plot_gain",
    "plot_comparison",

    # Polar
    "plot_polar_pattern",
    "plot_polar_gain",
    "plot_polar_comparison",
    "plot_polar_filled",

    # 3D
    "plot_surface_3d",
    "plot_scatter_3d",
    "spherical_to_cartesian",

    # Colormap
    "normalize_data",
    "apply_colormap",
    "generate_heatmap",
    "scalar_to_color",
    "plot_colormap",
]