import logging
import sys
from pathlib import Path

def get_logger(name: str, log_file: str = 'app.log', level: int = logging.INFO) -> logging.Logger:
    """Configures and returns a standard application logger."""
    logger = logging.getLogger(name)
    logger.setLevel(level)

    # Prevent duplicate handlers if logger is re-initialized
    if not logger.handlers:
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )

        # Console output
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)

        # File output
        file_path = Path(log_file)
        file_handler = logging.FileHandler(file_path)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger

def log_execution_time(logger: logging.Logger, func_name: str, duration: float):
    """Utility for logging function execution performance metrics."""
    logger.info(f"execution of {func_name} completed in {duration:.4f} seconds")

def format_exception(e: Exception) -> str:
    """Standardized formatting for caught application exceptions."""
    return f"{type(e).__name__}: {str(e)}"