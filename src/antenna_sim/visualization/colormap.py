"""
============================================================
Colormap Utilities
============================================================

Provides:
- Standard colormaps for visualization
- Normalization helpers
- Color scaling utilities

Designed for:
- 2D/3D plots
- Heatmaps
- Radiation intensity visualization

Author: Antenna Radiation Simulator
"""

import numpy as np
import matplotlib.pyplot as plt

# ============================================================
# Available Colormaps
# ============================================================

AVAILABLE_COLORMAPS = [
    "viridis",
    "plasma",
    "inferno",
    "magma",
    "cividis",
    "jet",
    "turbo",
]


# ============================================================
# Normalize Data
# ============================================================

def normalize_data(data):
    """
    Normalize data to [0, 1]
    """

    data = np.array(data, dtype=float)

    min_val = np.min(data)
    max_val = np.max(data)

    if max_val - min_val == 0:
        return np.zeros_like(data)

    return (data - min_val) / (max_val - min_val)


# ============================================================
# Apply Colormap
# ============================================================

def apply_colormap(data, cmap_name="viridis"):
    """
    Map normalized data to RGBA colors
    """

    if cmap_name not in AVAILABLE_COLORMAPS:
        raise ValueError(f"Unsupported colormap: {cmap_name}")

    norm_data = normalize_data(data)

    cmap = plt.get_cmap(cmap_name)

    return cmap(norm_data)


# ============================================================
# Generate Heatmap Colors
# ============================================================

def generate_heatmap(data, cmap_name="viridis"):
    """
    Generate heatmap color matrix
    """

    colors = apply_colormap(data, cmap_name)

    return colors


# ============================================================
# Get Scalar Color
# ============================================================

def scalar_to_color(value, cmap_name="viridis"):
    """
    Convert single scalar to color
    """

    norm_value = normalize_data([value])[0]

    cmap = plt.get_cmap(cmap_name)

    return cmap(norm_value)


# ============================================================
# Plot with Colormap
# ============================================================

def plot_colormap(data, cmap_name="viridis", title="Colormap Visualization"):
    """
    Display data using a colormap
    """

    data = np.array(data)

    plt.figure()

    plt.imshow(data, cmap=cmap_name, aspect="auto")

    plt.colorbar()

    plt.title(title)

    plt.tight_layout()
    plt.show()


# ============================================================
# Debug
# ============================================================

if __name__ == "__main__":
    sample_data = np.random.rand(10, 10)

    plot_colormap(sample_data, cmap_name="viridis")

    colors = apply_colormap(sample_data.flatten())
    print("Sample RGBA colors:", colors[:5])