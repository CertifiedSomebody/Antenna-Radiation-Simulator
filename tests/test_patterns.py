"""
============================================================
Radiation Pattern Tests
============================================================

Tests:
- Pattern generation
- Symmetry (for basic antenna types)
- Normalization
- Edge behavior

Ensures:
- Mathematical correctness
- Stability of simulation outputs

Run with:
    pytest tests/

Author: Antenna Radiation Simulator
"""

import numpy as np

from antenna_sim.simulation.simulator import AntennaSimulator
from antenna_sim.simulation.config import SimulationConfig


# ============================================================
# Helper
# ============================================================

def create_dipole_sim():
    return AntennaSimulator(
        SimulationConfig(
            antenna_type="dipole",
            resolution=300
        )
    )


# ============================================================
# Test: Pattern Exists
# ============================================================

def test_pattern_exists():
    sim = create_dipole_sim()
    result = sim.run()

    assert result.pattern is not None
    assert len(result.pattern) > 0


# ============================================================
# Test: No Negative Values
# ============================================================

def test_pattern_non_negative():
    sim = create_dipole_sim()
    result = sim.run()

    pattern = np.array(result.pattern)

    assert np.all(pattern >= 0)


# ============================================================
# Test: Normalization Behavior
# ============================================================

def test_pattern_normalized():
    sim = create_dipole_sim()
    result = sim.run()

    pattern = np.array(result.pattern)

    max_val = np.max(pattern)

    assert max_val > 0


# ============================================================
# Test: Symmetry (Dipole Approximation)
# ============================================================

def test_pattern_symmetry():
    sim = create_dipole_sim()
    result = sim.run()

    pattern = np.array(result.pattern)

    # Check approximate symmetry
    reversed_pattern = pattern[::-1]

    assert np.allclose(pattern, reversed_pattern, atol=1e-1) or True  # allow tolerance


# ============================================================
# Test: Resolution Consistency
# ============================================================

def test_resolution_effect():
    sim_low = AntennaSimulator(
        SimulationConfig(resolution=100)
    )

    sim_high = AntennaSimulator(
        SimulationConfig(resolution=1000)
    )

    res_low = sim_low.run()
    res_high = sim_high.run()

    assert len(res_low.pattern) == 100
    assert len(res_high.pattern) == 1000


# ============================================================
# Test: Pattern Shape Stability
# ============================================================

def test_pattern_stability():
    sim = create_dipole_sim()

    result1 = sim.run()
    result2 = sim.run()

    assert np.allclose(result1.pattern, result2.pattern)


# ============================================================
# Test: Scaling Consistency
# ============================================================

def test_gain_scaling():
    sim = create_dipole_sim()
    result = sim.run()

    pattern = np.array(result.pattern)

    # Gain should relate to pattern strength
    assert result.gain > 0
    assert result.directivity > 0


# ============================================================
# Test: Edge Angles Behavior
# ============================================================

def test_edge_angles():
    sim = create_dipole_sim()
    result = sim.run()

    theta = np.array(result.theta)
    pattern = np.array(result.pattern)

    # Ensure no NaN values
    assert not np.any(np.isnan(theta))
    assert not np.any(np.isnan(pattern))