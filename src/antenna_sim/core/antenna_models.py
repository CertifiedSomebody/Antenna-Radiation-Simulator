"""
============================================================
Antenna Models - Core Radiation Definitions (FIXED)
============================================================
"""

import numpy as np

EPSILON = 1e-12


# ============================================================
# Base Utilities
# ============================================================

def _safe_normalize(pattern):
    max_val = np.max(np.abs(pattern))
    if max_val < EPSILON:
        return pattern
    return pattern / max_val


def _validate_theta(theta):
    if not isinstance(theta, np.ndarray):
        raise TypeError("theta must be a numpy array")
    if theta.ndim != 1:
        raise ValueError("theta must be a 1D array")


# ============================================================
# Antenna Models (FIXED: accept **kwargs)
# ============================================================

def isotropic(theta, normalize=True, **kwargs):
    """
    Ideal isotropic radiator
    """
    _validate_theta(theta)

    gain = kwargs.get("gain", 1.0)  # optional support

    pattern = np.ones_like(theta) * gain

    return _safe_normalize(pattern) if normalize else pattern


def dipole(theta, length=0.5, normalize=True, **kwargs):
    """
    Half-wave dipole approximation
    """
    _validate_theta(theta)

    gain = kwargs.get("gain", 1.0)  # optional support

    theta = np.clip(theta, EPSILON, np.pi - EPSILON)

    numerator = np.cos((np.pi * length) * np.cos(theta)) - np.cos(np.pi * length)
    denominator = np.sin(theta)

    pattern = np.abs(numerator / (denominator + EPSILON))

    pattern *= gain

    return _safe_normalize(pattern) if normalize else pattern


def directional(theta, exponent=4, normalize=True, **kwargs):
    _validate_theta(theta)

    gain = kwargs.get("gain", 1.0)

    pattern = np.abs(np.cos(theta)) ** exponent
    pattern *= gain

    return _safe_normalize(pattern) if normalize else pattern


def monopole(theta, normalize=True, **kwargs):
    _validate_theta(theta)

    gain = kwargs.get("gain", 1.0)

    pattern = np.abs(np.sin(theta))
    pattern[theta > np.pi] = 0

    pattern *= gain

    return _safe_normalize(pattern) if normalize else pattern


def patch_antenna(theta, width=1.0, normalize=True, **kwargs):
    _validate_theta(theta)

    gain = kwargs.get("gain", 1.0)

    pattern = (np.cos(theta) * np.sinc(width * np.sin(theta))) ** 2
    pattern = np.abs(pattern)

    pattern *= gain

    return _safe_normalize(pattern) if normalize else pattern


# ============================================================
# Registry
# ============================================================

ANTENNA_MODELS = {
    "isotropic": isotropic,
    "dipole": dipole,
    "directional": directional,
    "monopole": monopole,
    "patch": patch_antenna,
}


def get_model(name):
    if name not in ANTENNA_MODELS:
        raise ValueError(f"Unknown antenna model: {name}")
    return ANTENNA_MODELS[name]


def list_models():
    return list(ANTENNA_MODELS.keys())


def generate_pattern(model_name, theta, **kwargs):
    model = get_model(model_name)
    return model(theta, **kwargs)


# ============================================================
# Debug
# ============================================================

if __name__ == "__main__":
    import matplotlib.pyplot as plt

    theta = np.linspace(0, 2 * np.pi, 1000)

    plt.figure()
    ax = plt.subplot(111, polar=True)

    for name in list_models():
        pattern = generate_pattern(name, theta)
        ax.plot(theta, pattern, label=name)

    plt.legend()
    plt.title("Antenna Model Comparison")
    plt.show()