#!/usr/bin/env python3
"""
============================================================
Antenna Radiation Simulator - Development Runner
============================================================

This script runs the project in development mode.

Features:
- Auto project root detection
- PYTHONPATH setup for src/ layout
- Debug mode support
- Environment validation
- Clean logging output
- Optional hot-reload support (basic)

Usage:
    python scripts/run_dev.py

Optional:
    python scripts/run_dev.py --debug
"""

import os
import sys
import argparse
import subprocess
from pathlib import Path

# ============================================================
# Configuration
# ============================================================

PROJECT_NAME = "Antenna Radiation Simulator"
MAIN_FILE = "main.py"
SRC_DIR = "src"

# ============================================================
# Logging Utilities
# ============================================================

def log(msg):
    print(f"[DEV] {msg}")

def warn(msg):
    print(f"[WARN] {msg}")

def error(msg):
    print(f"[ERROR] {msg}")
    sys.exit(1)

# ============================================================
# Core Helpers
# ============================================================

def find_project_root():
    """Find project root by locating main.py"""
    current = Path(__file__).resolve()

    for parent in [current] + list(current.parents):
        if (parent / MAIN_FILE).exists():
            return parent

    error("Could not locate project root (main.py not found).")

def setup_pythonpath(root):
    """Ensure src/ is in PYTHONPATH"""
    src_path = root / SRC_DIR

    if not src_path.exists():
        error(f"Missing src directory: {src_path}")

    sys.path.insert(0, str(src_path))
    os.environ["PYTHONPATH"] = str(src_path)

    log(f"PYTHONPATH set to: {src_path}")

def check_dependencies():
    """Basic dependency check"""
    log("Checking dependencies...")

    required = ["numpy", "matplotlib", "yaml"]

    missing = []
    for pkg in required:
        try:
            __import__(pkg)
        except ImportError:
            missing.append(pkg)

    if missing:
        warn(f"Missing packages: {missing}")
        warn("Run: pip install -r requirements.txt")
    else:
        log("All core dependencies available")

def run_main(root, debug=False):
    """Run main.py"""
    main_path = root / MAIN_FILE

    if not main_path.exists():
        error("main.py not found!")

    cmd = [sys.executable, str(main_path)]

    env = os.environ.copy()

    if debug:
        env["APP_DEBUG"] = "1"
        log("Debug mode enabled")

    log(f"Launching {PROJECT_NAME}...")

    try:
        subprocess.run(cmd, cwd=root, env=env)
    except KeyboardInterrupt:
        log("Execution stopped by user")
    except Exception as e:
        error(f"Failed to run application: {e}")

# ============================================================
# Optional: Basic Hot Reload (simple version)
# ============================================================

def watch_and_restart(root, debug=False):
    """
    Simple file watcher for auto-restart (basic implementation)
    """
    log("Starting dev watcher (basic)...")

    import time

    last_mtime = {}

    def get_mtimes():
        mtimes = {}
        for path in root.rglob("*.py"):
            try:
                mtimes[path] = path.stat().st_mtime
            except:
                pass
        return mtimes

    last_mtime = get_mtimes()

    while True:
        run_main(root, debug)

        log("Watching for file changes...")

        while True:
            time.sleep(1)
            current_mtime = get_mtimes()

            if current_mtime != last_mtime:
                log("Changes detected, restarting...")
                last_mtime = current_mtime
                break

# ============================================================
# CLI Arguments
# ============================================================

def parse_args():
    parser = argparse.ArgumentParser(description="Run app in development mode")

    parser.add_argument(
        "--debug",
        action="store_true",
        help="Enable debug mode"
    )

    parser.add_argument(
        "--watch",
        action="store_true",
        help="Enable auto-restart on code changes"
    )

    return parser.parse_args()

# ============================================================
# Main
# ============================================================

def main():
    args = parse_args()

    log("Starting development runner...")

    root = find_project_root()
    log(f"Project root: {root}")

    setup_pythonpath(root)
    check_dependencies()

    if args.watch:
        watch_and_restart(root, args.debug)
    else:
        run_main(root, args.debug)

    log("Dev session ended.")

if __name__ == "__main__":
    main()