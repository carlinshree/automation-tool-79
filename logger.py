import logging
from logging.handlers import RotatingFileHandler
import os

def setup_logger(name='automation-tool-79', log_file='app.log', level=logging.INFO):
    """Configures a rotating file logger for system tracking."""
    logger = logging.getLogger(name)
    logger.setLevel(level)

    # Prevent duplicate handlers if logger is re-initialized
    if not logger.handlers:
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )

        # Rotate logs: max 5MB, keep 3 backups
        handler = RotatingFileHandler(
            log_file, maxBytes=5*1024*1024, backupCount=3
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)

        # Optional stream handler for console output
        console = logging.StreamHandler()
        console.setFormatter(formatter)
        logger.addHandler(console)

    return logger

# Global instance for project usage
logger = setup_logger()