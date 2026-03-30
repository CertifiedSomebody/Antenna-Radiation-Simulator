"""
============================================================
3D Surface Visualization
============================================================

Provides:
- 3D radiation pattern visualization
- Scatter / surface plots
- Spherical to Cartesian conversion

Author: Antenna Radiation Simulator
"""

import numpy as np
import matplotlib.pyplot as plt

from ..utils.maths_utils import normalize
from ..utils.constants import DEFAULT_LINE_WIDTH

# ============================================================
# Spherical → Cartesian Conversion
# ============================================================

def spherical_to_cartesian(theta, phi, r):
    """
    Convert spherical coordinates to Cartesian
    """

    theta = np.array(theta)
    phi = np.array(phi)
    r = np.array(r)

    x = r * np.sin(theta) * np.cos(phi)
    y = r * np.sin(theta) * np.sin(phi)
    z = r * np.cos(theta)

    return x, y, z


# ============================================================
# 3D Surface Plot
# ============================================================

def plot_surface_3d(theta, phi, pattern, title="3D Radiation Pattern"):
    """
    Plot a 3D radiation surface
    """

    theta = np.array(theta)
    phi = np.array(phi)
    pattern = normalize(pattern)

    THETA, PHI = np.meshgrid(theta, phi)

    if pattern.shape != THETA.shape:
        raise ValueError("Pattern shape must match theta/phi grid")

    # Convert spherical to Cartesian
    X = pattern * np.sin(THETA) * np.cos(PHI)
    Y = pattern * np.sin(THETA) * np.sin(PHI)
    Z = pattern * np.cos(THETA)

    fig = plt.figure()
    ax = fig.add_subplot(111, projection="3d")

    surf = ax.plot_surface(
        X,
        Y,
        Z,
        cmap="viridis",
        linewidth=0,
        antialiased=True
    )

    fig.colorbar(surf, shrink=0.5, aspect=10)

    ax.set_title(title)

    plt.tight_layout()
    plt.show()


# ============================================================
# 3D Scatter Plot
# ============================================================

def plot_scatter_3d(theta, phi, pattern, title="3D Scatter Radiation"):
    """
    Plot radiation as 3D scatter (point cloud)
    """

    theta = np.array(theta)
    phi = np.array(phi)
    pattern = normalize(pattern)

    THETA, PHI = np.meshgrid(theta, phi)

    if pattern.shape != THETA.shape:
        raise ValueError("Pattern shape must match theta/phi grid")

    X = pattern * np.sin(THETA) * np.cos(PHI)
    Y = pattern * np.sin(THETA) * np.sin(PHI)
    Z = pattern * np.cos(THETA)

    fig = plt.figure()
    ax = fig.add_subplot(111, projection="3d")

    scatter = ax.scatter(
        X,
        Y,
        Z,
        c=pattern,
        cmap="viridis"
    )

    fig.colorbar(scatter, shrink=0.5, aspect=10)

    ax.set_title(title)

    plt.tight_layout()
    plt.show()


# ============================================================
# Debug
# ============================================================

if __name__ == "__main__":
    theta = np.linspace(0, np.pi, 100)
    phi = np.linspace(0, 2 * np.pi, 100)

    THETA, PHI = np.meshgrid(theta, phi)

    # Example radiation pattern (dipole-like)
    pattern = np.abs(np.sin(THETA))

    plot_surface_3d(theta, phi, pattern)
    plot_scatter_3d(theta, phi, pattern)