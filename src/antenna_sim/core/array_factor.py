"""
============================================================
Array Factor Computation Module
============================================================

This module computes the array factor for multi-element
antenna systems.

Supports:
- Linear arrays
- Circular arrays
- Beam steering via phase shift

Design:
-------
- Vectorized NumPy implementation
- Scalable for large arrays
- Compatible with beamforming systems

Author: Antenna Radiation Simulator
"""

import numpy as np

# ============================================================
# Constants
# ============================================================

EPSILON = 1e-12


# ============================================================
# Utility Functions
# ============================================================

def _validate_inputs(theta, elements, spacing):
    if not isinstance(theta, np.ndarray):
        raise TypeError("theta must be a numpy array")

    if elements <= 0:
        raise ValueError("elements must be > 0")

    if spacing <= 0:
        raise ValueError("spacing must be > 0")


def _safe_normalize(pattern):
    max_val = np.max(np.abs(pattern))
    if max_val < EPSILON:
        return pattern
    return pattern / max_val


# ============================================================
# Linear Array Factor
# ============================================================

def linear_array_factor(
    theta,
    elements=8,
    spacing=0.5,
    wavelength=1.0,
    progressive_phase=0.0,
    normalize=True
):
    """
    Compute array factor for a linear antenna array

    Parameters:
        theta : angles (radians)
        elements : number of antenna elements
        spacing : spacing in wavelengths
        wavelength : wavelength
        progressive_phase : phase shift between elements (radians)
    """

    _validate_inputs(theta, elements, spacing)

    k = 2 * np.pi / wavelength  # wave number

    # Element indices centered around zero
    n = np.arange(elements) - (elements - 1) / 2

    # Compute phase term
    psi = k * spacing * np.cos(theta) + progressive_phase

    # Array factor (vectorized)
    af = np.zeros_like(theta, dtype=np.complex128)

    for i in range(elements):
        af += np.exp(1j * n[i] * psi)

    pattern = np.abs(af)

    return _safe_normalize(pattern) if normalize else pattern


# ============================================================
# Circular Array Factor
# ============================================================

def circular_array_factor(
    theta,
    elements=8,
    radius=0.5,
    wavelength=1.0,
    progressive_phase=0.0,
    normalize=True
):
    """
    Compute array factor for circular antenna array
    """

    _validate_inputs(theta, elements, radius)

    k = 2 * np.pi / wavelength

    af = np.zeros_like(theta, dtype=np.complex128)

    # Angular positions of elements
    phi_n = np.linspace(0, 2 * np.pi, elements, endpoint=False)

    for phi in phi_n:
        phase = k * radius * np.cos(theta - phi) + progressive_phase
        af += np.exp(1j * phase)

    pattern = np.abs(af)

    return _safe_normalize(pattern) if normalize else pattern


# ============================================================
# Beam Steering Helper
# ============================================================

def compute_steering_phase(angle_deg, spacing=0.5, wavelength=1.0):
    """
    Compute progressive phase shift required for beam steering
    """

    angle_rad = np.deg2rad(angle_deg)
    k = 2 * np.pi / wavelength

    return -k * spacing * np.cos(angle_rad)


# ============================================================
# Unified Interface
# ============================================================

def compute_array_factor(
    theta,
    array_type="linear",
    elements=8,
    spacing=0.5,
    radius=0.5,
    wavelength=1.0,
    steering_angle_deg=0.0,
    normalize=True
):
    """
    Unified array factor interface

    Supports:
        - linear
        - circular
    """

    # Compute steering phase
    phase = compute_steering_phase(
        steering_angle_deg,
        spacing=spacing,
        wavelength=wavelength
    )

    if array_type == "linear":
        return linear_array_factor(
            theta,
            elements=elements,
            spacing=spacing,
            wavelength=wavelength,
            progressive_phase=phase,
            normalize=normalize
        )

    elif array_type == "circular":
        return circular_array_factor(
            theta,
            elements=elements,
            radius=radius,
            wavelength=wavelength,
            progressive_phase=phase,
            normalize=normalize
        )

    else:
        raise ValueError(f"Unknown array type: {array_type}")


# ============================================================
# Debug / Visualization
# ============================================================

if __name__ == "__main__":
    import matplotlib.pyplot as plt

    theta = np.linspace(0, 2 * np.pi, 1000)

    # Test linear array
    pattern_linear = compute_array_factor(
        theta,
        array_type="linear",
        elements=8,
        steering_angle_deg=30
    )

    # Test circular array
    pattern_circular = compute_array_factor(
        theta,
        array_type="circular",
        elements=8
    )

    fig = plt.figure(figsize=(6, 6))
    ax = fig.add_subplot(111, polar=True)

    ax.plot(theta, pattern_linear, label="Linear (Steered)")
    ax.plot(theta, pattern_circular, label="Circular")

    plt.legend()
    plt.title("Array Factor Comparison")
    plt.show()