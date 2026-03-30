"""
============================================================
Antenna Simulation Engine
============================================================

This module:
- Bridges Config → Core → Results
- Executes simulation pipeline
- Returns structured SimulationResult

Author: Antenna Radiation Simulator
"""

import numpy as np

from .config import SimulationConfig
from .results import SimulationResult, build_result


# ============================================================
# Main Simulator Class
# ============================================================

class AntennaSimulator:
    def __init__(self, config: SimulationConfig):
        self.config = config
        self.config.validate()

    # ========================================================
    # Core Simulation Logic
    # ========================================================

    def run(self) -> SimulationResult:
        """
        Execute simulation and return results
        """

        theta = np.linspace(
            0,
            2 * np.pi,
            self.config.resolution
        )

        pattern = self._compute_pattern(theta)

        # Compute metrics
        directivity = self._compute_directivity(pattern)
        gain = directivity * self.config.efficiency

        data = {
            "theta": theta,
            "pattern": pattern,
            "directivity": directivity,
            "gain": gain
        }

        result = build_result(data)

        return result

    # ========================================================
    # Pattern Calculation
    # ========================================================

    def _compute_pattern(self, theta):
        """
        Compute radiation pattern based on antenna type
        """

        if self.config.antenna_type == "dipole":
            pattern = np.abs(np.sin(theta))

        elif self.config.antenna_type == "isotropic":
            pattern = np.ones_like(theta)

        elif self.config.antenna_type == "array":
            pattern = self._array_factor(theta)

        else:
            raise ValueError("Unknown antenna type")

        return pattern

    # ========================================================
    # Array Factor (Basic Model)
    # ========================================================

    def _array_factor(self, theta):
        """
        Uniform Linear Array (ULA) approximation
        """

        k = 2 * np.pi * self.config.frequency / 3e8  # wave number

        n = np.arange(self.config.elements)
        spacing = self.config.spacing

        af = np.zeros_like(theta, dtype=complex)

        for i, th in enumerate(theta):
            phase = k * spacing * n * np.cos(th)
            af[i] = np.sum(np.exp(1j * phase))

        return np.abs(af)

    # ========================================================
    # Directivity Estimation
    # ========================================================

    def _compute_directivity(self, pattern):
        """
        Approximate directivity from radiation pattern
        """

        power = np.abs(pattern) ** 2
        avg_power = np.mean(power)

        if avg_power == 0:
            return 0

        directivity = np.max(power) / avg_power

        return float(directivity)


# ============================================================
# Convenience Function
# ============================================================

def run_simulation(config: SimulationConfig) -> SimulationResult:
    """
    One-line simulation runner
    """

    simulator = AntennaSimulator(config)
    result = simulator.run()

    return result


# ============================================================
# Debug
# ============================================================

if __name__ == "__main__":
    from .config import default_config

    config = default_config()
    config.antenna_type = "dipole"
    config.resolution = 500

    result = run_simulation(config)

    print(result.summary())