"""
============================================================
Simulation Integration Tests
============================================================

Tests:
- Full simulation pipeline
- Config handling
- Result integrity
- Consistency across runs

Covers:
- Simulator core functionality
- Interaction between modules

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

def create_default_sim():
    return AntennaSimulator(
        SimulationConfig(
            antenna_type="array",
            frequency=2.4e9,
            elements=8,
            spacing=0.5,
            resolution=200
        )
    )


# ============================================================
# Test: Full Simulation Run
# ============================================================

def test_simulation_runs():
    sim = create_default_sim()
    result = sim.run()

    assert result is not None
    assert hasattr(result, "pattern")


# ============================================================
# Test: Result Fields Exist
# ============================================================

def test_result_fields():
    sim = create_default_sim()
    result = sim.run()

    assert result.pattern is not None
    assert result.theta is not None
    assert result.directivity is not None
    assert result.gain is not None
    assert result.beamwidth is not None


# ============================================================
# Test: Pattern and Theta Length Match
# ============================================================

def test_theta_pattern_alignment():
    sim = create_default_sim()
    result = sim.run()

    assert len(result.pattern) == len(result.theta)


# ============================================================
# Test: Deterministic Output
# ============================================================

def test_deterministic_behavior():
    sim1 = create_default_sim()
    sim2 = create_default_sim()

    res1 = sim1.run()
    res2 = sim2.run()

    assert np.allclose(res1.pattern, res2.pattern)


# ============================================================
# Test: Changing Parameters Affects Output
# ============================================================

def test_parameter_sensitivity():
    sim1 = AntennaSimulator(
        SimulationConfig(elements=4)
    )

    sim2 = AntennaSimulator(
        SimulationConfig(elements=12)
    )

    res1 = sim1.run()
    res2 = sim2.run()

    assert not np.allclose(res1.pattern, res2.pattern)


# ============================================================
# Test: Frequency Impact
# ============================================================

def test_frequency_effect():
    sim_low = AntennaSimulator(
        SimulationConfig(frequency=1e9)
    )

    sim_high = AntennaSimulator(
        SimulationConfig(frequency=5e9)
    )

    res_low = sim_low.run()
    res_high = sim_high.run()

    assert not np.allclose(res_low.pattern, res_high.pattern)


# ============================================================
# Test: No Invalid Values
# ============================================================

def test_no_nan_or_inf():
    sim = create_default_sim()
    result = sim.run()

    pattern = np.array(result.pattern)

    assert not np.any(np.isnan(pattern))
    assert not np.any(np.isinf(pattern))


# ============================================================
# Test: Multiple Runs Stability
# ============================================================

def test_multiple_runs_stability():
    sim = create_default_sim()

    results = [sim.run() for _ in range(5)]

    for i in range(1, len(results)):
        assert np.allclose(results[0].pattern, results[i].pattern)


# ============================================================
# Test: Resolution Consistency
# ============================================================

def test_resolution_consistency():
    sim = AntennaSimulator(
        SimulationConfig(resolution=300)
    )

    result = sim.run()

    assert len(result.pattern) == 300


# ============================================================
# Test: Beamwidth Validity
# ============================================================

def test_beamwidth_valid():
    sim = create_default_sim()
    result = sim.run()

    assert result.beamwidth >= 0


# ============================================================
# Test: Directivity and Gain Relationship
# ============================================================

def test_directivity_gain_relationship():
    sim = create_default_sim()
    result = sim.run()

    # Basic sanity: both should be positive
    assert result.directivity > 0
    assert result.gain > 0