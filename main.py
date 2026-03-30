"""
============================================================
Antenna Radiation Simulator - Main Entry Point
============================================================

This is the main launcher for:
- Simulation execution
- GUI startup
- CLI fallback

Run:
    python main.py

Author: Antenna Radiation Simulator
"""

import sys

from antenna_sim.simulation.config import SimulationConfig
from antenna_sim.simulation.simulator import AntennaSimulator

from antenna_sim.gui.main_window import MainWindow


# ============================================================
# Simulation Runner
# ============================================================

def run_simulation():
    config = SimulationConfig(
        antenna_type="array",
        frequency=2.4e9,
        elements=8,
        spacing=0.5,
        resolution=300
    )

    simulator = AntennaSimulator(config)
    result = simulator.run()

    print("\n=== Simulation Results ===")
    print(f"Gain: {result.gain}")
    print(f"Directivity: {result.directivity}")
    print(f"Beamwidth: {result.beamwidth}")
    print("Simulation completed successfully.\n")

    return result


# ============================================================
# GUI Launcher
# ============================================================

def launch_gui():
    app = MainWindow()
    app.run()


# ============================================================
# CLI Mode (Optional)
# ============================================================

def cli_mode():
    print("Running in CLI mode...\n")
    run_simulation()


# ============================================================
# Entry Point
# ============================================================

if __name__ == "__main__":
    if len(sys.argv) > 1:
        mode = sys.argv[1].lower()

        if mode == "cli":
            cli_mode()
        elif mode == "sim":
            run_simulation()
        elif mode == "gui":
            launch_gui()
        else:
            print("Unknown mode. Use: cli | sim | gui")
    else:
        # Default: launch GUI
        launch_gui()