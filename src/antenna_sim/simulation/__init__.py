"""
============================================================
Simulation Package - Antenna Simulation Layer
============================================================

This package acts as an abstraction layer between:
- GUI (input/output)
- Core computation modules

Responsibilities:
-----------------
- Manage simulation workflows
- Handle configuration inputs
- Structure simulation outputs
- Provide clean API for external use

Structure:
----------
- simulator.py : Main simulation engine
- config.py    : Configuration management
- results.py   : Result formatting and utilities

Usage:
------
    from antenna_sim.simulation import run_simulation

    results = run_simulation(config)

Design Goals:
-------------
- Clean separation from core physics
- Flexible configuration system
- Reusable simulation pipelines
- Easy integration with GUI & CLI

Author: Antenna Radiation Simulator
"""

# ============================================================
# Version
# ============================================================

__version__ = "1.0.0"

# ============================================================
# Core Simulation API
# ============================================================

from .simulator import (
    AntennaSimulator,
    run_simulation,
)

# ============================================================
# Configuration
# ============================================================

from .config import (
    SimulationConfig,
    load_config,
    save_config,
    default_config,
)

# ============================================================
# Results Handling
# ============================================================

from .results import (
    SimulationResult,
    format_results,
    export_to_csv,
    export_to_json,
)

# ============================================================
# Public API
# ============================================================

__all__ = [
    # Simulation Engine
    "AntennaSimulator",
    "run_simulation",

    # Config
    "SimulationConfig",
    "load_config",
    "save_config",
    "default_config",

    # Results
    "SimulationResult",
    "format_results",
    "export_to_csv",
    "export_to_json",
]

# ============================================================
# Initialization Hook
# ============================================================

def _init_simulation():
    """
    Internal initialization for simulation layer.

    Future:
    - preload configs
    - register simulation presets
    - logging setup
    """
    pass


_init_simulation()

# ============================================================
# Debug Helper
# ============================================================

def _debug_info():
    return {
        "version": __version__,
        "modules": __all__,
    }