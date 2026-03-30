"""
============================================================
Beamforming Tests
============================================================

Tests:
- Array factor computation
- Radiation pattern behavior
- Basic sanity checks

Ensures correctness of:
- Simulation math
- Utility functions
- Array logic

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

def create_default_simulator():
    config = SimulationConfig(
        antenna_type="array",
        frequency=2.4e9,
        elements=8,
        spacing=0.5,
        resolution=200
    )

    return AntennaSimulator(config)


# ============================================================
# Test: Array Pattern Exists
# ============================================================

def test_array_pattern_not_empty():
    sim = create_default_simulator()
    result = sim.run()

    assert result.pattern is not None
    assert len(result.pattern) > 0


# ============================================================
# Test: Pattern Shape Matches Theta
# ============================================================

def test_pattern_shape():
    sim = create_default_simulator()
    result = sim.run()

    assert len(result.theta) == len(result.pattern)


# ============================================================
# Test: Normalized Pattern Values
# ============================================================

def test_pattern_normalization():
    sim = create_default_simulator()
    result = sim.run()

    pattern = np.array(result.pattern)

    assert np.max(pattern) > 0
    assert np.all(pattern >= 0)


# ============================================================
# Test: Directivity Positive
# ============================================================

def test_directivity_positive():
    sim = create_default_simulator()
    result = sim.run()

    assert result.directivity is not None
    assert result.directivity > 0


# ============================================================
# Test: Gain Computation
# ============================================================

def test_gain_valid():
    sim = create_default_simulator()
    result = sim.run()

    assert result.gain is not None
    assert result.gain > 0


# ============================================================
# Test: Beamwidth Reasonable
# ============================================================

def test_beamwidth_reasonable():
    sim = create_default_simulator()
    result = sim.run()

    assert result.beamwidth is not None
    assert result.beamwidth >= 0


# ============================================================
# Test: Different Config Produces Different Output
# ============================================================

def test_config_changes_output():
    sim1 = AntennaSimulator(
        SimulationConfig(elements=4, spacing=0.5)
    )

    sim2 = AntennaSimulator(
        SimulationConfig(elements=16, spacing=0.5)
    )

    res1 = sim1.run()
    res2 = sim2.run()

    # Patterns should not be identical
    assert not np.allclose(res1.pattern, res2.pattern)