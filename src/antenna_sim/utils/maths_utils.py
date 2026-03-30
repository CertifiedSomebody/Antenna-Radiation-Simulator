"""
============================================================
Mathematical Utilities
============================================================

Provides reusable math functions for:
- Signal processing
- Antenna calculations
- Geometry operations
- Conversions

Designed to be:
- Fast
- Reusable
- Clean and readable

Author: Antenna Radiation Simulator
"""

import numpy as np
import math

from .constants import SPEED_OF_LIGHT, PI, TWO_PI, DEG_TO_RAD, RAD_TO_DEG

# ============================================================
# Angle Conversions
# ============================================================

def deg_to_rad(deg):
    return deg * DEG_TO_RAD


def rad_to_deg(rad):
    return rad * RAD_TO_DEG


# ============================================================
# Signal Utilities
# ============================================================

def normalize(signal):
    """
    Normalize signal to range [0, 1]
    """
    signal = np.array(signal)

    max_val = np.max(signal)
    if max_val == 0:
        return signal

    return signal / max_val


def db(value):
    """
    Convert to decibel (dB)
    """
    value = np.array(value)
    value = np.where(value <= 0, 1e-12, value)
    return 10 * np.log10(value)


def inverse_db(db_value):
    """
    Convert from dB to linear scale
    """
    return 10 ** (db_value / 10)


# ============================================================
# Wave / Antenna Utilities
# ============================================================

def wavelength(frequency):
    """
    λ = c / f
    """
    if frequency <= 0:
        raise ValueError("Frequency must be positive")

    return SPEED_OF_LIGHT / frequency


def wave_number(frequency):
    """
    k = 2π / λ
    """
    return TWO_PI / wavelength(frequency)


# ============================================================
# Array / Pattern Utilities
# ============================================================

def array_factor(theta, elements, spacing, frequency):
    """
    Uniform Linear Array (ULA) factor

    Simplified form for simulation purposes
    """

    k = wave_number(frequency)

    n = np.arange(elements)
    af = np.zeros_like(theta, dtype=complex)

    for i, th in enumerate(theta):
        phase = k * spacing * n * np.cos(th)
        af[i] = np.sum(np.exp(1j * phase))

    return np.abs(af)


# ============================================================
# Geometry Utilities
# ============================================================

def distance_2d(x1, y1, x2, y2):
    return math.sqrt((x2 - x1)**2 + (y2 - y1)**2)


def midpoint(x1, y1, x2, y2):
    return ((x1 + x2) / 2, (y1 + y2) / 2)


# ============================================================
# Interpolation
# ============================================================

def linear_interpolate(x, y, x_new):
    """
    Simple linear interpolation
    """
    return np.interp(x_new, x, y)


# ============================================================
# Numerical Utilities
# ============================================================

def safe_divide(a, b):
    """
    Avoid division by zero
    """
    return a / b if b != 0 else 0


def clamp(value, min_value, max_value):
    """
    Restrict value within bounds
    """
    return max(min_value, min(value, max_value))


# ============================================================
# Statistics Utilities
# ============================================================

def mean(values):
    return np.mean(values)


def rms(values):
    """
    Root Mean Square
    """
    values = np.array(values)
    return np.sqrt(np.mean(values ** 2))


# ============================================================
# Debug
# ============================================================

if __name__ == "__main__":
    print("Degrees to radians:", deg_to_rad(180))
    print("Radians to degrees:", rad_to_deg(PI))

    signal = np.array([1, 2, 3, 4])
    print("Normalized:", normalize(signal))

    freq = 2.4e9
    print("Wavelength:", wavelength(freq))