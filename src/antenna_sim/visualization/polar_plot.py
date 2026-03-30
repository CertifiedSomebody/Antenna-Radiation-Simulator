"""
============================================================
Polar Plot Visualization
============================================================

Provides:
- Polar representation of radiation patterns
- Gain visualization in angular domain
- Multi-pattern comparison in polar form

Essential for:
- Antenna radiation analysis
- RF engineering visualization

Author: Antenna Radiation Simulator
"""

import numpy as np
import matplotlib.pyplot as plt

from ..utils.maths_utils import normalize, db
from ..utils.constants import DEFAULT_LINE_WIDTH


# ============================================================
# Polar Radiation Pattern
# ============================================================

def plot_polar_pattern(theta, pattern, title="Polar Radiation Pattern", scale="linear"):
    """
    Plot radiation pattern in polar coordinates
    """

    theta = np.array(theta)
    pattern = np.array(pattern)

    if scale == "db":
        pattern = db(pattern)
        pattern = normalize(pattern)
    else:
        pattern = normalize(pattern)

    plt.figure()

    ax = plt.subplot(111, projection="polar")

    ax.plot(theta, pattern, linewidth=DEFAULT_LINE_WIDTH)

    ax.set_title(title)

    plt.tight_layout()
    plt.show()


# ============================================================
# Polar Gain Plot
# ============================================================

def plot_polar_gain(theta, gain, title="Polar Gain Plot"):
    """
    Plot gain in polar coordinates
    """

    theta = np.array(theta)
    gain = np.array(gain)

    gain = normalize(gain)

    plt.figure()

    ax = plt.subplot(111, projection="polar")

    ax.plot(theta, gain, linewidth=DEFAULT_LINE_WIDTH)

    ax.set_title(title)

    plt.tight_layout()
    plt.show()


# ============================================================
# Multi-Pattern Polar Comparison
# ============================================================

def plot_polar_comparison(theta, patterns, labels=None, title="Polar Comparison"):
    """
    Compare multiple radiation patterns in polar form
    """

    theta = np.array(theta)

    plt.figure()

    ax = plt.subplot(111, projection="polar")

    for i, pattern in enumerate(patterns):
        label = labels[i] if labels else f"Pattern {i+1}"
        ax.plot(theta, normalize(pattern), linewidth=DEFAULT_LINE_WIDTH, label=label)

    ax.set_title(title)
    ax.legend(loc="upper right", bbox_to_anchor=(1.3, 1.1))

    plt.tight_layout()
    plt.show()


# ============================================================
# Filled Polar Plot (Heat Style)
# ============================================================

def plot_polar_filled(theta, pattern, title="Filled Polar Plot"):
    """
    Filled radiation pattern (heat-like visualization)
    """

    theta = np.array(theta)
    pattern = normalize(pattern)

    plt.figure()

    ax = plt.subplot(111, projection="polar")

    ax.fill(theta, pattern, alpha=0.3)

    ax.plot(theta, pattern, linewidth=DEFAULT_LINE_WIDTH)

    ax.set_title(title)

    plt.tight_layout()
    plt.show()


# ============================================================
# Debug
# ============================================================

if __name__ == "__main__":
    theta = np.linspace(0, 2 * np.pi, 500)
    pattern = np.abs(np.sin(theta))

    plot_polar_pattern(theta, pattern)
    plot_polar_pattern(theta, pattern, scale="db")

    plot_polar_filled(theta, pattern)