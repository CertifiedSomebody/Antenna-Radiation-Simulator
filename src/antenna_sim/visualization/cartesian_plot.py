"""
============================================================
Cartesian Plotting Utilities
============================================================

Provides:
- 2D Cartesian plots for simulation results
- Radiation pattern visualization
- Gain and signal plotting

Designed for:
- GUI embedding (Tkinter, PyQt, etc.)
- Matplotlib integration

Author: Antenna Radiation Simulator
"""

import numpy as np
import matplotlib.pyplot as plt

from ..utils.maths_utils import normalize, db
from ..utils.constants import DEFAULT_LINE_WIDTH

# ============================================================
# Radiation Pattern Plot (2D)
# ============================================================

def plot_radiation_pattern(theta, pattern, title="Radiation Pattern", scale="linear"):
    """
    Plot radiation pattern in Cartesian coordinates
    """

    theta = np.array(theta)
    pattern = np.array(pattern)

    if scale == "db":
        pattern = db(pattern)
    else:
        pattern = normalize(pattern)

    plt.figure()

    plt.plot(theta, pattern, linewidth=DEFAULT_LINE_WIDTH)

    plt.title(title)
    plt.xlabel("Angle (radians)")
    plt.ylabel("Normalized Amplitude" if scale == "linear" else "dB")

    plt.grid(True)

    plt.tight_layout()
    plt.show()


# ============================================================
# Gain Plot
# ============================================================

def plot_gain(theta, gain, title="Gain vs Angle"):
    """
    Plot gain in Cartesian form
    """

    theta = np.array(theta)
    gain = np.array(gain)

    plt.figure()

    plt.plot(theta, gain, linewidth=DEFAULT_LINE_WIDTH)

    plt.title(title)
    plt.xlabel("Angle (radians)")
    plt.ylabel("Gain")

    plt.grid(True)

    plt.tight_layout()
    plt.show()


# ============================================================
# Multiple Pattern Comparison
# ============================================================

def plot_comparison(theta, patterns, labels=None, title="Pattern Comparison"):
    """
    Plot multiple radiation patterns for comparison
    """

    theta = np.array(theta)

    plt.figure()

    for i, pattern in enumerate(patterns):
        label = labels[i] if labels else f"Pattern {i+1}"
        plt.plot(theta, normalize(pattern), linewidth=DEFAULT_LINE_WIDTH, label=label)

    plt.title(title)
    plt.xlabel("Angle (radians)")
    plt.ylabel("Normalized Amplitude")

    plt.legend()
    plt.grid(True)

    plt.tight_layout()
    plt.show()


# ============================================================
# Debug
# ============================================================

if __name__ == "__main__":
    theta = np.linspace(0, 2 * np.pi, 500)
    pattern = np.abs(np.sin(theta))

    plot_radiation_pattern(theta, pattern, scale="linear")
    plot_radiation_pattern(theta, pattern, scale="db")