import os
import logging
from typing import Any, Dict

logger = logging.getLogger(__name__)

def load_config_value(key: str, default: Any = None) -> Any:
    """Retrieves environment configuration with safety checks."""
    try:
        value = os.getenv(key)
        if value is None:
            if default is not None:
                return default
            raise KeyError(f"Missing required environment variable: {key}")
        return value
    except KeyError as e:
        logger.error(f"Configuration failure: {e}")
        raise
    except Exception as e:
        logger.critical(f"Unexpected error accessing config {key}: {e}")
        return default

def validate_path(path: str) -> str:
    """Ensures path exists and is accessible."""
    try:
        if not path or not isinstance(path, str):
            raise ValueError("Invalid path format")
        
        if not os.path.exists(path):
            os.makedirs(path, exist_ok=True)
            logger.info(f"Created missing directory: {path}")
            
        return os.path.abspath(path)
    except (OSError, PermissionError) as e:
        logger.error(f"Filesystem error at {path}: {e}")
        raise RuntimeError(f"Cannot access path: {path}") from e