#!/usr/bin/env python3
"""
============================================================
Antenna Radiation Simulator - Build Script
============================================================

This script builds a standalone executable using PyInstaller.

Features:
- Cleans previous builds
- Bundles assets and configs
- Supports custom icon
- Cross-platform aware
- Logging and error handling

Usage:
    python scripts/build_exe.py

Requirements:
    pip install pyinstaller
"""

import os
import sys
import shutil
import subprocess
from pathlib import Path

# ============================================================
# Configuration
# ============================================================

PROJECT_NAME = "AntennaRadiationSimulator"
ENTRY_POINT = "main.py"

ICON_PATH = "assets/icons/app_icon.ico"   # Use .ico for Windows
ASSETS_DIR = "assets"
CONFIGS_DIR = "configs"

DIST_DIR = "dist"
BUILD_DIR = "build"
SPEC_FILE = f"{PROJECT_NAME}.spec"

# Hidden imports (important for matplotlib, numpy, tkinter)
HIDDEN_IMPORTS = [
    "numpy",
    "matplotlib",
    "matplotlib.backends.backend_tkagg",
    "tkinter",
    "yaml"
]

# ============================================================
# Utility Functions
# ============================================================

def log(message):
    print(f"[BUILD] {message}")


def error(message):
    print(f"[ERROR] {message}")
    sys.exit(1)


def clean():
    """Remove previous build artifacts"""
    log("Cleaning previous builds...")

    for folder in [DIST_DIR, BUILD_DIR]:
        if os.path.exists(folder):
            shutil.rmtree(folder)
            log(f"Removed {folder}")

    if os.path.exists(SPEC_FILE):
        os.remove(SPEC_FILE)
        log(f"Removed {SPEC_FILE}")


def check_requirements():
    """Ensure PyInstaller is installed"""
    log("Checking PyInstaller installation...")
    try:
        subprocess.run(
            ["pyinstaller", "--version"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=True
        )
    except Exception:
        error("PyInstaller is not installed. Run: pip install pyinstaller")


def build_command():
    """Construct PyInstaller command"""

    log("Building PyInstaller command...")

    cmd = [
        "pyinstaller",
        "--name", PROJECT_NAME,
        "--onefile",
        "--windowed",
        ENTRY_POINT
    ]

    # Add icon if exists
    if os.path.exists(ICON_PATH):
        cmd.extend(["--icon", ICON_PATH])
        log(f"Using icon: {ICON_PATH}")
    else:
        log("Icon not found, skipping...")

    # Add hidden imports
    for module in HIDDEN_IMPORTS:
        cmd.extend(["--hidden-import", module])

    # Add assets and configs
    if os.path.exists(ASSETS_DIR):
        cmd.extend(["--add-data", f"{ASSETS_DIR}{os.pathsep}{ASSETS_DIR}"])
        log("Including assets folder")

    if os.path.exists(CONFIGS_DIR):
        cmd.extend(["--add-data", f"{CONFIGS_DIR}{os.pathsep}{CONFIGS_DIR}"])
        log("Including configs folder")

    return cmd


def run_build(cmd):
    """Execute PyInstaller build"""
    log("Running PyInstaller build...")

    try:
        subprocess.run(cmd, check=True)
        log("Build completed successfully!")
    except subprocess.CalledProcessError as e:
        error(f"Build failed: {e}")


def post_build():
    """Post build steps"""
    log("Running post-build steps...")

    dist_path = Path(DIST_DIR)

    if not dist_path.exists():
        error("Dist folder not found after build!")

    log(f"Executable created at: {dist_path.resolve()}")

    # Optional: print file size
    exe_files = list(dist_path.glob("*"))
    for file in exe_files:
        size_mb = file.stat().st_size / (1024 * 1024)
        log(f"{file.name} -> {size_mb:.2f} MB")


# ============================================================
# Main Execution
# ============================================================

def main():
    log("Starting build process...")

    check_requirements()
    clean()

    cmd = build_command()

    log("Executing command:")
    print(" ".join(cmd))

    run_build(cmd)
    post_build()

    log("All done! 🚀")


if __name__ == "__main__":
    main()