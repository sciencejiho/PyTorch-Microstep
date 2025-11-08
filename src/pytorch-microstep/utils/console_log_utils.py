import logging
import os
import random
import sys
import time
from pathlib import Path

from colorama import Fore, Style, init

init(autoreset=True)

# Define the project root and default log file path
PROJECT_ROOT = Path(__file__).resolve().parents[3]
DEFAULT_LOG_DIR = PROJECT_ROOT / "var" / "logs"
DEFAULT_LOG_FILE = DEFAULT_LOG_DIR / "default_log.log"

# Global variable to store the current log file path
_current_log_file = None
_global_log_file = None
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

def set_log_file(filename: str):
    """Sets the global log file for the application."""
    global _global_log_file
    _global_log_file = filename

def _configure_logger(log_file=None):
    """Configures the logger to write to a specific file."""
    global _current_log_file
    
    target_log_file = log_file or _global_log_file
    
    if target_log_file:
        log_file_path = DEFAULT_LOG_DIR / target_log_file
    else:
        log_file_path = DEFAULT_LOG_FILE

    if log_file_path == _current_log_file:
        return

    _current_log_file = log_file_path
    _current_log_file.parent.mkdir(parents=True, exist_ok=True)

    # Remove existing handlers
    if logger.hasHandlers():
        logger.handlers.clear()

    # Create a new file handler
    file_handler = logging.FileHandler(_current_log_file)
    file_handler.setLevel(logging.INFO)

    # Create a formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S %Z'
    )
    file_handler.setFormatter(formatter)

    # Add the file handler to the logger
    logger.addHandler(file_handler)

# -----------------------------------------------------------------------------
# Simulates Linux boot logs with accurate bracket spacing and color.
# Only 'OK', 'FAILED', 'TIME', 'DEPEND' are bracketed and centered.
# All other lines are indented to align with bracketed lines.
# -----------------------------------------------------------------------------

# LOG_LEVELS = {
#     "DEBUG": 0,
#     "INFO": 1,
#     "OK": 1,
#     "WARNING": 2,
#     "DEPEND": 2,
#     "ERROR": 3,
#     "FAILED": 3,
#     "TIME": 3,
#     "RESULT": 4,
# }
_terminal_log_level = 1 # Default level

def set_terminal_log_level(level: int):
    """Sets the minimum log level for terminal output."""
    global _terminal_log_level
    _terminal_log_level = level


def log_line(status, message, level=1, log_file=None, print_to_terminal=None):
    """
    Logs a message to the configured log file and prints to the console based on log level.

    The `print_to_terminal` parameter can be used to override the level check:
    - If `True` or `False`, it forces or suppresses printing.
    - If `None` (default), printing is determined by comparing the message's
      `level` against the global terminal log level.
    """
    _configure_logger(log_file)

    # Map status to logging level for file logging
    level_map = {
        "OK":      logging.INFO,
        "INFO":    logging.INFO,
        "FAILED":  logging.ERROR,
        "TIME":    logging.ERROR,
        "DEPEND":  logging.WARNING,
        "WARNING": logging.WARNING,
        "RESULT":  logging.INFO,
    }
    log_level = level_map.get(status.upper(), logging.INFO)

    # Log to file
    logger.log(log_level, message)

    # Determine whether to print to terminal
    should_print = False
    if print_to_terminal is not None:
        should_print = print_to_terminal
    else:
        if level >= _terminal_log_level:
            should_print = True

    # Optionally print to terminal
    if should_print:
        timestamp = time.strftime('%Y-%m-%d %H:%M:%S %Z')
        status_upper = status.upper()
        bracketed_statuses = ["OK", "FAILED", "TIME", "DEPEND"]

        if status_upper in bracketed_statuses:
            padded = status_upper.center(6)
            color = {
                "OK": Fore.GREEN,
                "FAILED": Fore.RED,
                "TIME": Fore.RED,     # Treated as failure
                "DEPEND": Fore.YELLOW
            }.get(status_upper, Fore.WHITE)
            print(f"{timestamp} [{color}{padded}{Style.RESET_ALL}] {message}")
        else:
            # Non-bracketed, just leading indentation for alignment
            print(f"{timestamp} {' ' * 9}{message}")

def clear_console():
    """Clear the console screen."""
    os.system('clear' if os.name == 'posix' else 'cls')

