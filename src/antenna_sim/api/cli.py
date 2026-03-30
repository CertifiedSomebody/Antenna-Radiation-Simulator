#!/usr/bin/env python3
"""
============================================================
Antenna Radiation Simulator - CLI Interface
============================================================

Provides a command-line interface to run antenna simulations
without the GUI.

Features:
- Select antenna types
- Configure frequency, gain, beam angle
- Enable/disable beamforming
- Export plots
- Debug mode

Usage:
    python -m antenna_sim.api.cli --antenna dipole

Example:
    python -m antenna_sim.api.cli \
        --antenna dipole \
        --frequency 2.4e9 \
        --beam-angle 30 \
        --export
"""

import argparse
import sys
import numpy as np
import matplotlib.pyplot as plt

# ============================================================
# Imports from Core (will connect to your modules)
# ============================================================

try:
    from antenna_sim.core import antenna_models
except ImportError:
    print("[ERROR] Could not import core modules. Check PYTHONPATH.")
    sys.exit(1)

# ============================================================
# Logging Helpers
# ============================================================

def log(msg):
    print(f"[CLI] {msg}")

def error(msg):
    print(f"[ERROR] {msg}")
    sys.exit(1)

# ============================================================
# Argument Parser
# ============================================================

def parse_args():
    parser = argparse.ArgumentParser(
        description="Antenna Radiation Pattern Simulator CLI"
    )

    parser.add_argument(
        "--antenna",
        type=str,
        default="dipole",
        choices=["dipole", "isotropic", "directional"],
        help="Antenna type"
    )

    parser.add_argument(
        "--frequency",
        type=float,
        default=2.4e9,
        help="Frequency in Hz"
    )

    parser.add_argument(
        "--gain",
        type=float,
        default=1.0,
        help="Gain multiplier"
    )

    parser.add_argument(
        "--beam-angle",
        type=float,
        default=0.0,
        help="Beam steering angle (degrees)"
    )

    parser.add_argument(
        "--resolution",
        type=int,
        default=1000,
        help="Angular resolution"
    )

    parser.add_argument(
        "--export",
        action="store_true",
        help="Export plot as image"
    )

    parser.add_argument(
        "--output",
        type=str,
        default="radiation_pattern.png",
        help="Output file name"
    )

    parser.add_argument(
        "--debug",
        action="store_true",
        help="Enable debug mode"
    )

    return parser.parse_args()

# ============================================================
# Core Simulation Logic (CLI version)
# ============================================================

def generate_pattern(args):
    log("Generating radiation pattern...")

    theta = np.linspace(0, 2 * np.pi, args.resolution)

    # Select antenna model
    if args.antenna == "dipole":
        pattern = antenna_models.dipole(theta)

    elif args.antenna == "isotropic":
        pattern = antenna_models.isotropic(theta)

    elif args.antenna == "directional":
        pattern = antenna_models.directional(theta)

    else:
        error(f"Unknown antenna type: {args.antenna}")

    # Apply gain
    pattern = pattern * args.gain

    # Beam steering (simple shift)
    if args.beam_angle != 0:
        shift = np.deg2rad(args.beam_angle)
        pattern = np.roll(pattern, int(shift / (2 * np.pi) * len(pattern)))

    # Normalize
    max_val = np.max(pattern)
    if max_val > 0:
        pattern = pattern / max_val

    return theta, pattern

# ============================================================
# Visualization
# ============================================================

def plot_pattern(theta, pattern, args):
    log("Rendering plot...")

    fig = plt.figure(figsize=(6, 6))
    ax = fig.add_subplot(111, polar=True)

    ax.plot(theta, pattern, linewidth=2)
    ax.set_title(f"{args.antenna.capitalize()} Antenna Pattern")

    ax.grid(True)

    if args.export:
        plt.savefig(args.output, dpi=300)
        log(f"Saved output to {args.output}")

    plt.show()

# ============================================================
# Main Entry
# ============================================================

def main():
    args = parse_args()

    log("Starting CLI simulation...")

    if args.debug:
        log(f"Arguments: {vars(args)}")

    theta, pattern = generate_pattern(args)

    plot_pattern(theta, pattern, args)

    log("Simulation complete.")

# ============================================================
# Entry Point
# ============================================================

if __name__ == "__main__":
    main()