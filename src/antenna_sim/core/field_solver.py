"""
============================================================
Electromagnetic Field Solver
============================================================

This module provides simplified electromagnetic field
calculations based on antenna radiation patterns.

It bridges radiation patterns to physical EM quantities:
- Electric field (E)
- Magnetic field (H)
- Power density (S)

Design:
-------
- Physics-inspired (far-field approximation)
- Vectorized NumPy operations
- Compatible with simulation pipeline

Author: Antenna Radiation Simulator
"""

import numpy as np

# ============================================================
# Physical Constants
# ============================================================

EPSILON_0 = 8.854e-12        # Permittivity of free space
MU_0 = 4 * np.pi * 1e-7      # Permeability of free space
ETA_0 = 377                  # Free space impedance (Ohms)

EPSILON = 1e-12


# ============================================================
# Utilities
# ============================================================

def _safe_normalize(arr):
    max_val = np.max(np.abs(arr))
    if max_val < EPSILON:
        return arr
    return arr / max_val


def _validate_inputs(theta, r):
    if not isinstance(theta, np.ndarray):
        raise TypeError("theta must be numpy array")

    if r <= 0:
        raise ValueError("Distance r must be > 0")


# ============================================================
# Field Calculations
# ============================================================

def compute_e_field(
    pattern,
    theta,
    r=1.0,
    power=1.0,
    normalize=True
):
    """
    Compute electric field magnitude (far-field approximation)

    E ∝ sqrt(Pattern * Power) / r
    """

    _validate_inputs(theta, r)

    pattern = np.abs(pattern)

    # E-field proportional to sqrt of power density
    E = np.sqrt(pattern * power) / (r + EPSILON)

    return _safe_normalize(E) if normalize else E


def compute_h_field(E_field, normalize=True):
    """
    Compute magnetic field from electric field

    H = E / η
    """

    H = E_field / (ETA_0 + EPSILON)

    return _safe_normalize(H) if normalize else H


def compute_power_density(E_field, normalize=True):
    """
    Compute power density (Poynting vector magnitude)

    S = E^2 / η
    """

    S = (E_field ** 2) / (ETA_0 + EPSILON)

    return _safe_normalize(S) if normalize else S


# ============================================================
# Combined Field Solver
# ============================================================

def compute_field_strength(
    pattern,
    theta,
    r=1.0,
    power=1.0,
    return_all=False,
    normalize=True
):
    """
    Compute full EM field characteristics

    Returns:
        - E-field
        - H-field
        - Power density
    """

    E = compute_e_field(pattern, theta, r, power, normalize=False)
    H = compute_h_field(E, normalize=False)
    S = compute_power_density(E, normalize=False)

    if normalize:
        E = _safe_normalize(E)
        H = _safe_normalize(H)
        S = _safe_normalize(S)

    if return_all:
        return {
            "E": E,
            "H": H,
            "S": S
        }

    return S  # default: power density


# ============================================================
# Radiation Intensity
# ============================================================

def compute_radiation_intensity(pattern, normalize=True):
    """
    Radiation intensity U(θ)

    U ∝ |Pattern|^2
    """

    U = np.abs(pattern) ** 2

    return _safe_normalize(U) if normalize else U


# ============================================================
# Directivity Calculation (IMPORTANT CONCEPT)
# ============================================================

def compute_directivity(pattern, theta):
    """
    Compute directivity of antenna

    D = 4π * U_max / ∫ U dΩ
    """

    U = np.abs(pattern) ** 2

    U_max = np.max(U)

    # Approximate integral using numerical integration
    dtheta = theta[1] - theta[0]
    integral = np.sum(U * np.sin(theta)) * dtheta

    if integral < EPSILON:
        return 0

    D = (4 * np.pi * U_max) / (integral + EPSILON)

    return D


# ============================================================
# Gain Calculation
# ============================================================

def compute_gain(pattern, efficiency=1.0, theta=None):
    """
    Compute antenna gain

    Gain = efficiency × directivity
    """

    if theta is None:
        raise ValueError("theta required for gain calculation")

    D = compute_directivity(pattern, theta)

    return efficiency * D


# ============================================================
# Debug / Visualization
# ============================================================

if __name__ == "__main__":
    import matplotlib.pyplot as plt

    theta = np.linspace(0, 2 * np.pi, 1000)

    # Sample pattern (dipole-like)
    pattern = np.abs(np.sin(theta))

    fields = compute_field_strength(pattern, theta, return_all=True)

    fig = plt.figure(figsize=(6, 6))
    ax = fig.add_subplot(111, polar=True)

    ax.plot(theta, fields["E"], label="E-field")
    ax.plot(theta, fields["H"], label="H-field")
    ax.plot(theta, fields["S"], label="Power Density")

    plt.legend()
    plt.title("Field Solver Output")
    plt.show()