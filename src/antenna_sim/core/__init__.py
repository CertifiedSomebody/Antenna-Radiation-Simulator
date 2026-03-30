"""
============================================================
Antenna Simulation Core Package
============================================================

This package contains the fundamental electromagnetic models
and computation logic for antenna radiation simulation.

It serves as the "physics engine" of the application.

Modules Included:
----------------
- antenna_models : Basic antenna radiation models
- radiation      : Radiation pattern computations
- array_factor   : Multi-element antenna arrays
- beamforming    : Beam steering and phase control
- field_solver   : Electromagnetic field calculations

Usage:
------
    from antenna_sim.core import dipole, isotropic

    pattern = dipole(theta)

Design Goals:
-------------
- High modularity
- Numerical efficiency (NumPy-based)
- Extensibility for advanced EM models
- Clean API exposure

"""

# ============================================================
# Versioning
# ============================================================

__version__ = "1.0.0"

# ============================================================
# Public API Imports (clean access layer)
# ============================================================

# Antenna models
from .antenna_models import (
    dipole,
    isotropic,
    directional,
)

# Radiation utilities
from .radiation import (
    compute_radiation_pattern,
    normalize_pattern,
)

# Array / Beamforming
from .array_factor import (
    compute_array_factor,
)

from .beamforming import (
    steer_beam,
)

# Field solver (optional advanced use)
from .field_solver import (
    compute_field_strength,
)

# ============================================================
# Public API Definition
# ============================================================

__all__ = [
    # Antenna models
    "dipole",
    "isotropic",
    "directional",

    # Radiation
    "compute_radiation_pattern",
    "normalize_pattern",

    # Array
    "compute_array_factor",

    # Beamforming
    "steer_beam",

    # Field solver
    "compute_field_strength",
]

# ============================================================
# Initialization Hook
# ============================================================

def _init_core():
    """
    Internal initialization for core module.

    Future extensions:
    - preload constants
    - configure numerical precision
    - register custom antenna models
    """
    pass


# Initialize core system
_init_core()

# ============================================================
# Debug Helper (Optional)
# ============================================================

def _debug_info():
    """
    Returns internal debug info for development/testing.
    """
    return {
        "version": __version__,
        "modules": __all__,
    }