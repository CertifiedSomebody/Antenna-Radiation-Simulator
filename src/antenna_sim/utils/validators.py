"""
============================================================
Validation Utilities
============================================================

Provides validation functions for:
- Config values
- User inputs
- Simulation parameters

Ensures:
- Data correctness
- Safe simulation execution
- Prevents invalid states

Author: Antenna Radiation Simulator
"""

import re
import numpy as np

from .constants import (
    MIN_FREQUENCY,
    MAX_FREQUENCY,
    MIN_RESOLUTION,
    MAX_RESOLUTION,
)

# ============================================================
# Numeric Validators
# ============================================================

def validate_positive(value, name="value"):
    if value <= 0:
        raise ValueError(f"{name} must be positive")


def validate_range(value, min_val, max_val, name="value"):
    if not (min_val <= value <= max_val):
        raise ValueError(f"{name} must be between {min_val} and {max_val}")


# ============================================================
# Frequency Validation
# ============================================================

def validate_frequency(freq):
    if not (MIN_FREQUENCY <= freq <= MAX_FREQUENCY):
        raise ValueError(
            f"Frequency must be between {MIN_FREQUENCY} and {MAX_FREQUENCY} Hz"
        )


# ============================================================
# Resolution Validation
# ============================================================

def validate_resolution(resolution):
    if not (MIN_RESOLUTION <= resolution <= MAX_RESOLUTION):
        raise ValueError(
            f"Resolution must be between {MIN_RESOLUTION} and {MAX_RESOLUTION}"
        )


# ============================================================
# Antenna Type Validation
# ============================================================

VALID_ANTENNA_TYPES = {"dipole", "isotropic", "array"}


def validate_antenna_type(antenna_type):
    if antenna_type not in VALID_ANTENNA_TYPES:
        raise ValueError(
            f"Invalid antenna type. Must be one of {VALID_ANTENNA_TYPES}"
        )


# ============================================================
# String Validation
# ============================================================

def validate_non_empty_string(value, name="string"):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{name} must be a non-empty string")


def validate_regex(value, pattern, name="value"):
    if not re.match(pattern, value):
        raise ValueError(f"{name} does not match required pattern")


# ============================================================
# Array Validation
# ============================================================

def validate_array(arr, name="array"):
    if not isinstance(arr, (list, np.ndarray)):
        raise ValueError(f"{name} must be a list or numpy array")

    if len(arr) == 0:
        raise ValueError(f"{name} cannot be empty")


# ============================================================
# Angle Validation
# ============================================================

def validate_angle(angle):
    """
    Ensure angle is within valid radians range
    """
    if not (-2 * np.pi <= angle <= 2 * np.pi):
        raise ValueError("Angle must be within [-2π, 2π]")


# ============================================================
# Simulation Parameter Validation
# ============================================================

def validate_spacing(spacing):
    if not (0.1 <= spacing <= 5):
        raise ValueError("Spacing must be between 0.1 and 5 (relative units)")


def validate_elements(elements):
    if elements < 1:
        raise ValueError("Elements must be at least 1")


# ============================================================
# Combined Config Validation
# ============================================================

def validate_config(config):
    """
    Validate full SimulationConfig object
    """

    validate_antenna_type(config.antenna_type)
    validate_frequency(config.frequency)
    validate_resolution(config.resolution)

    validate_elements(config.elements)
    validate_spacing(config.spacing)

    validate_positive(config.gain, "gain")
    validate_positive(config.efficiency, "efficiency")


# ============================================================
# Debug
# ============================================================

if __name__ == "__main__":
    try:
        validate_frequency(2.4e9)
        validate_resolution(1000)
        print("Validation passed ✔️")
    except ValueError as e:
        print("Validation failed ❌", e)