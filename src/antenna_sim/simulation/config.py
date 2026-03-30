"""
============================================================
Simulation Configuration Management
============================================================

Handles:
- Simulation parameters
- Validation
- Load/save configs (YAML / JSON)
- Default configuration

Acts as a structured interface between GUI/CLI and simulation engine.

Author: Antenna Radiation Simulator
"""

import json
import yaml
from dataclasses import dataclass, asdict, field
from typing import Any, Dict

# ============================================================
# Default Values
# ============================================================

DEFAULTS = {
    "antenna_type": "dipole",
    "frequency": 2.4e9,
    "gain": 1.0,
    "beam_angle": 0.0,
    "array_enabled": False,
    "elements": 8,
    "spacing": 0.5,
    "resolution": 1000,
    "scale": "linear",
    "efficiency": 1.0,
}

# ============================================================
# Config Dataclass
# ============================================================

@dataclass
class SimulationConfig:
    antenna_type: str = DEFAULTS["antenna_type"]
    frequency: float = DEFAULTS["frequency"]
    gain: float = DEFAULTS["gain"]
    beam_angle: float = DEFAULTS["beam_angle"]

    array_enabled: bool = DEFAULTS["array_enabled"]
    elements: int = DEFAULTS["elements"]
    spacing: float = DEFAULTS["spacing"]

    resolution: int = DEFAULTS["resolution"]
    scale: str = DEFAULTS["scale"]
    efficiency: float = DEFAULTS["efficiency"]

    metadata: Dict[str, Any] = field(default_factory=dict)

    # ========================================================
    # Validation
    # ========================================================

    def validate(self):
        if self.frequency <= 0:
            raise ValueError("Frequency must be > 0")

        if self.elements < 1:
            raise ValueError("Elements must be >= 1")

        if not (0.1 <= self.spacing <= 5):
            raise ValueError("Spacing out of realistic bounds")

        if self.scale not in ["linear", "db"]:
            raise ValueError("Scale must be 'linear' or 'db'")

        if self.resolution < 100:
            raise ValueError("Resolution too low")

    # ========================================================
    # Conversion
    # ========================================================

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]):
        return cls(**data)

    # ========================================================
    # Update
    # ========================================================

    def update(self, **kwargs):
        for key, value in kwargs.items():
            if hasattr(self, key):
                setattr(self, key, value)

        self.validate()

    # ========================================================
    # Pretty Print
    # ========================================================

    def __str__(self):
        return json.dumps(self.to_dict(), indent=2)


# ============================================================
# Default Config Factory
# ============================================================

def default_config() -> SimulationConfig:
    return SimulationConfig()


# ============================================================
# Load / Save Functions
# ============================================================

def load_config(path: str) -> SimulationConfig:
    """
    Load config from YAML or JSON file
    """

    with open(path, "r") as f:
        if path.endswith(".yaml") or path.endswith(".yml"):
            data = yaml.safe_load(f)
        elif path.endswith(".json"):
            data = json.load(f)
        else:
            raise ValueError("Unsupported file format")

    config = SimulationConfig.from_dict(data)
    config.validate()

    return config


def save_config(config: SimulationConfig, path: str):
    """
    Save config to YAML or JSON file
    """

    data = config.to_dict()

    with open(path, "w") as f:
        if path.endswith(".yaml") or path.endswith(".yml"):
            yaml.dump(data, f, sort_keys=False)
        elif path.endswith(".json"):
            json.dump(data, f, indent=2)
        else:
            raise ValueError("Unsupported file format")


# ============================================================
# Merge Utility
# ============================================================

def merge_configs(base: SimulationConfig, override: Dict[str, Any]) -> SimulationConfig:
    """
    Merge dictionary into existing config
    """

    new_config = SimulationConfig.from_dict(base.to_dict())
    new_config.update(**override)

    return new_config


# ============================================================
# Debug
# ============================================================

if __name__ == "__main__":
    cfg = default_config()
    print("Default Config:")
    print(cfg)

    cfg.update(frequency=5e9, elements=16)
    print("\nUpdated Config:")
    print(cfg)

    save_config(cfg, "test.yaml")
    loaded = load_config("test.yaml")

    print("\nLoaded Config:")
    print(loaded)