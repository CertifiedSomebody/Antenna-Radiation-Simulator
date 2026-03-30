"""
============================================================
Beamforming Module
============================================================

This module provides beam steering and beamforming utilities
for antenna radiation simulation.

Supports:
- Single antenna beam rotation
- Phased array beam steering
- Hybrid (element pattern × array factor)

Design:
-------
- Vectorized operations
- Compatible with antenna_models + array_factor
- Clean API for simulation layer

Author: Antenna Radiation Simulator
"""

import numpy as np

from .antenna_models import generate_pattern
from .array_factor import compute_array_factor

# ============================================================
# Constants
# ============================================================

EPSILON = 1e-12


# ============================================================
# Utilities
# ============================================================

def _safe_normalize(pattern):
    max_val = np.max(np.abs(pattern))
    if max_val < EPSILON:
        return pattern
    return pattern / max_val


def _validate_theta(theta):
    if not isinstance(theta, np.ndarray):
        raise TypeError("theta must be a numpy array")


# ============================================================
# Basic Beam Steering (Single Antenna)
# ============================================================

def steer_beam(pattern, theta, angle_deg):
    """
    Rotate (steer) a radiation pattern

    Parameters:
        pattern : array
        theta : angle array (radians)
        angle_deg : steering angle in degrees
    """

    _validate_theta(theta)

    if len(pattern) != len(theta):
        raise ValueError("pattern and theta must have same length")

    shift_rad = np.deg2rad(angle_deg)

    # Convert shift to index offset
    shift_idx = int((shift_rad / (2 * np.pi)) * len(theta))

    steered = np.roll(pattern, shift_idx)

    return _safe_normalize(steered)


# ============================================================
# Element Pattern × Array Factor Combination
# ============================================================

def apply_array_pattern(element_pattern, array_factor, normalize=True):
    """
    Combine element radiation pattern with array factor

    AF_total = ElementPattern × ArrayFactor
    """

    if len(element_pattern) != len(array_factor):
        raise ValueError("Pattern size mismatch")

    combined = element_pattern * array_factor

    return _safe_normalize(combined) if normalize else combined


# ============================================================
# Full Beamforming Pipeline
# ============================================================

def beamform(
    theta,
    antenna_type="dipole",
    array_enabled=False,
    elements=8,
    spacing=0.5,
    wavelength=1.0,
    steering_angle_deg=0.0,
    array_type="linear",
    normalize=True,
    **kwargs
):
    """
    Complete beamforming pipeline

    Parameters:
        theta : angle array
        antenna_type : base antenna model
        array_enabled : use array or single antenna
        elements : number of elements
        spacing : spacing in wavelengths
        wavelength : signal wavelength
        steering_angle_deg : beam direction
        array_type : linear | circular
        kwargs : passed to antenna model

    Returns:
        Final radiation pattern
    """

    _validate_theta(theta)

    # Step 1: Generate base element pattern
    element_pattern = generate_pattern(
        antenna_type,
        theta,
        **kwargs
    )

    # Step 2: Apply array factor (if enabled)
    if array_enabled:
        af = compute_array_factor(
            theta,
            array_type=array_type,
            elements=elements,
            spacing=spacing,
            wavelength=wavelength,
            steering_angle_deg=steering_angle_deg,
            normalize=True
        )

        combined = apply_array_pattern(element_pattern, af)

        return _safe_normalize(combined) if normalize else combined

    # Step 3: Single antenna steering
    else:
        if steering_angle_deg != 0:
            element_pattern = steer_beam(
                element_pattern,
                theta,
                steering_angle_deg
            )

        return _safe_normalize(element_pattern) if normalize else element_pattern


# ============================================================
# Beam Scan Utility (ADVANCED FEATURE)
# ============================================================

def beam_scan(
    theta,
    angles,
    antenna_type="dipole",
    **kwargs
):
    """
    Generate multiple beam patterns for different angles

    Useful for:
    - Visualization
    - Beam sweep analysis
    """

    results = {}

    for angle in angles:
        pattern = beamform(
            theta,
            antenna_type=antenna_type,
            steering_angle_deg=angle,
            **kwargs
        )
        results[angle] = pattern

    return results


# ============================================================
# Debug / Visualization
# ============================================================

if __name__ == "__main__":
    import matplotlib.pyplot as plt

    theta = np.linspace(0, 2 * np.pi, 1000)

    # Single antenna steering
    pattern_single = beamform(
        theta,
        antenna_type="dipole",
        steering_angle_deg=45
    )

    # Array beamforming
    pattern_array = beamform(
        theta,
        antenna_type="dipole",
        array_enabled=True,
        elements=8,
        steering_angle_deg=30
    )

    fig = plt.figure(figsize=(6, 6))
    ax = fig.add_subplot(111, polar=True)

    ax.plot(theta, pattern_single, label="Single (45°)")
    ax.plot(theta, pattern_array, label="Array (30°)")

    plt.legend()
    plt.title("Beamforming Comparison")
    plt.show()