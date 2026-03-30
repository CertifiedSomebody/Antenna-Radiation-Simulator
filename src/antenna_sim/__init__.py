"""
============================================================
Antenna Radiation Simulation Package (MAIN INIT)
============================================================
"""

__version__ = "1.0.0"

# ============================================================
# Simulation Layer
# ============================================================

from .simulation import (
    SimulationConfig,
    SimulationResult,
    AntennaSimulator,
    run_simulation,
)

# ============================================================
# Utilities (explicit imports recommended)
# ============================================================

from .utils.constants import (
    DEFAULT_LINE_WIDTH,
    SPEED_OF_LIGHT,
)

from .utils.maths_utils import (
    normalize,
    db,
    wavelength,
)

from .utils.validators import (
    validate_frequency,
)

from .utils.loggers import (
    setup_logger,
)

# ============================================================
# Visualization
# ============================================================

from .visualization import (
    plot_radiation_pattern,
    plot_surface_3d,
    plot_polar_pattern,
    plot_gain,
    plot_comparison,
    plot_polar_gain,
    plot_polar_comparison,
    plot_polar_filled,
)

# ============================================================
# Public API
# ============================================================

__all__ = [
    # Simulation
    "SimulationConfig",
    "SimulationResult",
    "AntennaSimulator",
    "run_simulation",

    # Visualization
    "plot_radiation_pattern",
    "plot_surface_3d",
    "plot_polar_pattern",
    "plot_gain",
    "plot_comparison",
    "plot_polar_gain",
    "plot_polar_comparison",
    "plot_polar_filled",

    # Utils
    "normalize",
    "db",
    "wavelength",
    "validate_frequency",
    "setup_logger",
]