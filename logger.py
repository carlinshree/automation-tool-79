import logging
import sys
from pathlib import Path

def get_logger(module_name: str):
    """Returns a configured logger instance for the specified module."""
    logger = logging.getLogger(module_name)
    
    if not logger.handlers:
        # Set default logging level to INFO
        logger.setLevel(logging.INFO)
        
        # Define a standard format for all log entries
        log_format = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )

        # Console handler for real-time monitoring via stdout
        console_stream = logging.StreamHandler(sys.stdout)
        console_stream.setFormatter(log_format)
        logger.addHandler(console_stream)

        # Persistent file logging for auditing and historical data
        try:
            log_path = Path("logs")
            log_path.mkdir(exist_ok=True)
            
            file_output = logging.FileHandler(
                log_path / "automation.log", 
                encoding="utf-8"
            )
            file_output.setFormatter(log_format)
            logger.addHandler(file_output)
        except (OSError, PermissionError) as error:
            # Graceful degradation if the filesystem is read-only
            logger.warning(f"could not initialize file logging: {error}")

    return logger

# Primary logger instance for the main application entry point
logger = get_logger("automation-tool-79")