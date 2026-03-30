"""
============================================================
Global Constants
============================================================

This module defines all reusable constants used across:
- simulation
- visualization
- GUI
- physics calculations

Keeping constants centralized ensures:
- consistency
- easy tuning
- better maintainability

Author: Antenna Radiation Simulator
"""

import math

# ============================================================
# Physical Constants
# ============================================================

SPEED_OF_LIGHT = 3e8  # m/s

PI = math.pi
TWO_PI = 2 * math.pi

# ============================================================
# Electromagnetic Constants
# ============================================================

MU_0 = 4 * PI * 1e-7  # Permeability of free space (H/m)
EPSILON_0 = 8.854e-12  # Permittivity of free space (F/m)

IMPEDANCE_FREE_SPACE = 377  # Ohms

# ============================================================
# Conversion Factors
# ============================================================

DEG_TO_RAD = PI / 180
RAD_TO_DEG = 180 / PI

# ============================================================
# Default Simulation Settings
# ============================================================

DEFAULT_FREQUENCY = 2.4e9  # Hz
DEFAULT_RESOLUTION = 1000

DEFAULT_ANTENNA_TYPE = "dipole"

# ============================================================
# Array Defaults
# ============================================================

DEFAULT_ARRAY_ELEMENTS = 8
DEFAULT_SPACING = 0.5  # wavelength units

# ============================================================
# GUI Defaults
# ============================================================

DEFAULT_WINDOW_WIDTH = 1200
DEFAULT_WINDOW_HEIGHT = 800

DEFAULT_THEME = "light"

# ============================================================
# Plotting Defaults
# ============================================================

DEFAULT_COLOR_MAP = "viridis"
DEFAULT_LINE_WIDTH = 2

# ============================================================
# Safety / Limits
# ============================================================

MIN_FREQUENCY = 1e3          # 1 kHz
MAX_FREQUENCY = 1e12         # 1 THz

MIN_RESOLUTION = 100
MAX_RESOLUTION = 10000

# ============================================================
# Utility Functions
# ============================================================

def clamp(value, min_value, max_value):
    """
    Restrict a value within bounds
    """
    return max(min_value, min(value, max_value))


def is_valid_frequency(freq):
    """
    Validate frequency range
    """
    return MIN_FREQUENCY <= freq <= MAX_FREQUENCY


def wavelength(frequency):
    """
    Calculate wavelength from frequency
    λ = c / f
    """
    if frequency <= 0:
        raise ValueError("Frequency must be positive")

    return SPEED_OF_LIGHT / frequency