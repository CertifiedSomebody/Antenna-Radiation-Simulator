"""
============================================================
Simulation Results Handling
============================================================

Provides:
- Structured result container
- Metrics computation
- Formatting utilities
- Export (CSV / JSON)

Acts as the output layer of the simulation pipeline.

Author: Antenna Radiation Simulator
"""

import json
import csv
import numpy as np
from dataclasses import dataclass, asdict
from typing import Dict, Any

# ============================================================
# Result Dataclass
# ============================================================

@dataclass
class SimulationResult:
    theta: np.ndarray
    pattern: np.ndarray

    # Optional fields
    directivity: float = None
    gain: float = None
    beamwidth: float = None

    metadata: Dict[str, Any] = None

    # ========================================================
    # Conversion
    # ========================================================

    def to_dict(self):
        return {
            "theta": self.theta.tolist(),
            "pattern": self.pattern.tolist(),
            "directivity": self.directivity,
            "gain": self.gain,
            "beamwidth": self.beamwidth,
            "metadata": self.metadata or {},
        }

    # ========================================================
    # Summary
    # ========================================================

    def summary(self) -> str:
        return (
            f"Simulation Result:\n"
            f"- Directivity: {self.directivity}\n"
            f"- Gain: {self.gain}\n"
            f"- Beamwidth: {self.beamwidth} deg\n"
        )


# ============================================================
# Formatting Utilities
# ============================================================

def format_results(result: SimulationResult) -> str:
    """
    Pretty format results for CLI/logging
    """

    return json.dumps({
        "directivity": result.directivity,
        "gain": result.gain,
        "beamwidth": result.beamwidth
    }, indent=2)


# ============================================================
# Beamwidth Calculation
# ============================================================

def compute_beamwidth(theta, pattern):
    """
    Half-Power Beamwidth (HPBW)
    """

    pattern = np.abs(pattern)
    pattern = pattern / np.max(pattern)

    half_power = 0.5
    indices = np.where(pattern >= half_power)[0]

    if len(indices) < 2:
        return 0

    bw = theta[indices[-1]] - theta[indices[0]]

    return float(np.degrees(bw))


# ============================================================
# Export Functions
# ============================================================

def export_to_json(result: SimulationResult, path="result.json"):
    with open(path, "w") as f:
        json.dump(result.to_dict(), f, indent=2)

    print(f"[EXPORT] JSON saved to {path}")


def export_to_csv(result: SimulationResult, path="result.csv"):
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)

        # Header
        writer.writerow(["theta", "pattern"])

        for t, p in zip(result.theta, result.pattern):
            writer.writerow([t, p])

    print(f"[EXPORT] CSV saved to {path}")


# ============================================================
# Result Builder
# ============================================================

def build_result(data: Dict[str, Any]) -> SimulationResult:
    """
    Convert core output into structured result
    """

    theta = data.get("theta")
    pattern = data.get("pattern")

    # Compute beamwidth
    beamwidth = compute_beamwidth(theta, pattern)

    return SimulationResult(
        theta=theta,
        pattern=pattern,
        directivity=data.get("directivity"),
        gain=data.get("gain"),
        beamwidth=beamwidth,
        metadata={}
    )


# ============================================================
# Debug
# ============================================================

if __name__ == "__main__":
    theta = np.linspace(0, 2 * np.pi, 1000)
    pattern = np.abs(np.sin(theta))

    result = SimulationResult(theta, pattern, directivity=2.1, gain=1.8)

    print(result.summary())

    export_to_json(result)
    export_to_csv(result)