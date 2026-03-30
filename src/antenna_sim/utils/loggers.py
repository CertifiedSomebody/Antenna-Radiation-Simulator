"""
============================================================
Logging Utilities
============================================================

Provides a centralized logging system for:
- Debugging
- Info tracking
- Error reporting
- Simulation tracing

Features:
- Configurable log levels
- File + console logging
- Clean formatting

Author: Antenna Radiation Simulator
"""

import logging
import os
from datetime import datetime

# ============================================================
# Log Levels
# ============================================================

LOG_LEVELS = {
    "debug": logging.DEBUG,
    "info": logging.INFO,
    "warning": logging.WARNING,
    "error": logging.ERROR,
    "critical": logging.CRITICAL,
}

# ============================================================
# Logger Setup
# ============================================================

def setup_logger(
    name="antenna_sim",
    level="info",
    log_to_file=True,
    log_dir="logs"
):
    """
    Create and configure a logger instance
    """

    logger = logging.getLogger(name)

    if logger.handlers:
        return logger  # Avoid duplicate handlers

    logger.setLevel(LOG_LEVELS.get(level, logging.INFO))

    formatter = logging.Formatter(
        "[%(asctime)s] [%(levelname)s] %(name)s: %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    # ========================================================
    # Console Handler
    # ========================================================

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # ========================================================
    # File Handler
    # ========================================================

    if log_to_file:
        os.makedirs(log_dir, exist_ok=True)

        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        log_file = os.path.join(log_dir, f"log_{timestamp}.txt")

        file_handler = logging.FileHandler(log_file)
        file_handler.setFormatter(formatter)

        logger.addHandler(file_handler)

    return logger


# ============================================================
# Global Logger Instance
# ============================================================

logger = setup_logger()


# ============================================================
# Convenience Wrappers
# ============================================================

def debug(msg):
    logger.debug(msg)


def info(msg):
    logger.info(msg)


def warning(msg):
    logger.warning(msg)


def error(msg):
    logger.error(msg)


def critical(msg):
    logger.critical(msg)


# ============================================================
# Exception Logging
# ============================================================

def log_exception(msg, exc: Exception):
    """
    Log an exception with traceback
    """
    logger.error(f"{msg}: {str(exc)}", exc_info=True)


# ============================================================
# Simulation Logging Helpers
# ============================================================

def log_simulation_start(config):
    logger.info("Simulation started")
    logger.debug(f"Config: {config}")


def log_simulation_end(result):
    logger.info("Simulation completed")
    logger.debug(f"Result: {result}")


# ============================================================
# Debug
# ============================================================

if __name__ == "__main__":
    info("Logger initialized")
    debug("This is a debug message")
    warning("This is a warning")
    error("This is an error")