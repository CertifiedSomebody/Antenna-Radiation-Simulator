"""
============================================================
Radiation Computation Module
============================================================

This module provides a unified interface for computing
antenna radiation patterns and associated EM properties.

It acts as the central bridge between:
- Antenna Models
- Beamforming / Array Factor
- Field Solver

Design:
-------
- Clean high-level API
- Modular pipeline
- Simulation-ready outputs

Author: Antenna Radiation Simulator
"""

import numpy as np

from .antenna_models import generate_pattern
from .beamforming import beamform
from .field_solver import (
    compute_field_strength,
    compute_directivity,
    compute_gain
)

# ============================================================
# Constants
# ============================================================

EPSILON = 1e-12


# ============================================================
# Utilities
# ============================================================

def normalize_pattern(pattern):
    """Normalize radiation pattern safely"""
    max_val = np.max(np.abs(pattern))
    if max_val < EPSILON:
        return pattern
    return pattern / max_val


def to_db(pattern):
    """Convert pattern to dB scale"""
    pattern = np.abs(pattern)
    pattern = np.maximum(pattern, EPSILON)
    return 10 * np.log10(pattern)


def generate_theta(resolution=1000):
    """Generate angular domain"""
    return np.linspace(0, 2 * np.pi, resolution)


# ============================================================
# Core Radiation Pipeline
# ============================================================

def compute_radiation_pattern(
    antenna_type="dipole",
    resolution=1000,
    frequency=2.4e9,
    array_enabled=False,
    elements=8,
    spacing=0.5,
    wavelength=None,
    steering_angle_deg=0.0,
    array_type="linear",
    normalize=True,
    scale="linear",
    return_fields=False,
    efficiency=1.0,
    **kwargs
):
    """
    Main radiation computation pipeline

    Returns:
        dict with:
            theta
            pattern
            (optional) fields, directivity, gain
    """

    # Step 1: Generate theta
    theta = generate_theta(resolution)

    # Step 2: Compute wavelength if not provided
    if wavelength is None:
        c = 3e8  # Speed of light
        wavelength = c / frequency

    # Step 3: Compute base pattern using beamforming pipeline
    pattern = beamform(
        theta,
        antenna_type=antenna_type,
        array_enabled=array_enabled,
        elements=elements,
        spacing=spacing,
        wavelength=wavelength,
        steering_angle_deg=steering_angle_deg,
        array_type=array_type,
        normalize=False,
        **kwargs
    )

    # Step 4: Normalize
    if normalize:
        pattern = normalize_pattern(pattern)

    # Step 5: Apply scaling
    if scale == "db":
        pattern_scaled = to_db(pattern)
    else:
        pattern_scaled = pattern

    result = {
        "theta": theta,
        "pattern": pattern_scaled,
        "raw_pattern": pattern,
    }

    # Step 6: Field computation (optional)
    if return_fields:
        fields = compute_field_strength(pattern, theta, return_all=True)

        result["fields"] = fields

        # Directivity and gain
        D = compute_directivity(pattern, theta)
        G = compute_gain(pattern, efficiency=efficiency, theta=theta)

        result["directivity"] = D
        result["gain"] = G

    return result


# ============================================================
# Comparison Utility
# ============================================================

def compare_antennas(
    antenna_list,
    resolution=1000,
    **kwargs
):
    """
    Generate patterns for multiple antennas

    Returns dict of patterns
    """

    results = {}

    for antenna in antenna_list:
        data = compute_radiation_pattern(
            antenna_type=antenna,
            resolution=resolution,
            **kwargs
        )

        results[antenna] = data

    return results


# ============================================================
# Beam Sweep Utility (ADVANCED)
# ============================================================

def beam_sweep(
    angles,
    antenna_type="dipole",
    resolution=1000,
    **kwargs
):
    """
    Generate multiple patterns across steering angles
    """

    results = {}

    for angle in angles:
        data = compute_radiation_pattern(
            antenna_type=antenna_type,
            resolution=resolution,
            steering_angle_deg=angle,
            **kwargs
        )

        results[angle] = data

    return results


# ============================================================
# Pattern Metrics
# ============================================================

def compute_beamwidth(pattern, theta):
    """
    Approximate half-power beamwidth (HPBW)
    """

    pattern = normalize_pattern(pattern)

    half_power = 0.5

    indices = np.where(pattern >= half_power)[0]

    if len(indices) < 2:
        return 0

    theta_bw = theta[indices[-1]] - theta[indices[0]]

    return np.rad2deg(theta_bw)


# ============================================================
# Debug / Visualization
# ============================================================

if __name__ == "__main__":
    import matplotlib.pyplot as plt

    # Example usage
    data = compute_radiation_pattern(
        antenna_type="dipole",
        array_enabled=True,
        elements=8,
        steering_angle_deg=30,
        return_fields=True
    )

    theta = data["theta"]
    pattern = data["pattern"]

    print(f"Directivity: {data.get('directivity', 'N/A')}")
    print(f"Gain: {data.get('gain', 'N/A')}")

    fig = plt.figure(figsize=(6, 6))
    ax = fig.add_subplot(111, polar=True)

    ax.plot(theta, pattern)
    ax.set_title("Radiation Pattern")

    plt.show()