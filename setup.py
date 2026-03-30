"""
============================================================
Antenna Radiation Simulator - Setup Configuration
============================================================

This script enables:
- Package installation
- Dependency management
- CLI entry point

Install with:
    pip install .

Author: Antenna Radiation Simulator
"""

from setuptools import setup, find_packages


# ============================================================
# Package Metadata
# ============================================================

setup(
    name="antenna_simulator",
    version="1.0.0",
    author="Antenna Radiation Simulator",
    author_email="your-email@example.com",
    description="A modular antenna radiation and beamforming simulation framework",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/your-username/antenna-simulator",

    # ============================================================
    # Package Configuration
    # ============================================================

    packages=find_packages(where="src"),
    package_dir={"": "src"},

    include_package_data=True,

    # ============================================================
    # Dependencies
    # ============================================================

    install_requires=[
        "numpy>=1.24.0",
        "scipy>=1.10.0",
        "matplotlib>=3.7.0",
        "pytest>=7.0.0",
    ],

    # ============================================================
    # Python Version Requirement
    # ============================================================

    python_requires=">=3.8",

    # ============================================================
    # Entry Points (CLI)
    # ============================================================

    entry_points={
        "console_scripts": [
            "antenna-sim=main:main",
        ],
    },

    # ============================================================
    # Classification
    # ============================================================

    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
)