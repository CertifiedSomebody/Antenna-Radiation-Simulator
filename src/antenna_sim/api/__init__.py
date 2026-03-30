"""
============================================================
Antenna Simulation API Package
============================================================

This package exposes external interfaces for interacting with
the Antenna Radiation Simulator.

It provides:
- CLI interface for command-line usage
- Future API hooks (REST, scripting, automation)

Usage:
    from antenna_sim.api import run_cli

"""

# ============================================================
# Public API Exports
# ============================================================

from .cli import main as run_cli

# Optional: versioning (can sync with setup.py later)
__version__ = "1.0.0"

# Define what gets exported when using *
__all__ = [
    "run_cli",
]

# ============================================================
# Internal Setup (Optional)
# ============================================================

def _init_api():
    """
    Internal initialization hook for API layer.

    Can be extended later for:
    - logging setup
    - environment validation
    - plugin loading
    """
    pass

# Run initialization
_init_api()