import os
import logging
from typing import Any, Dict, Optional

logger = logging.getLogger(__name__)

def load_config_value(key: str, default: Any = None) -> Any:
    """
    Retrieves configuration values from environment with edge case safety.
    Handles empty strings and type casting errors gracefully.
    """
    try:
        raw_value = os.getenv(key)
        if raw_value is None:
            return default
        
        # Strip whitespace for cleaner input
        value = raw_value.strip()
        if not value:
            return default

        return value
    except Exception as e:
        logger.error(f"config error for key {key}: {str(e)}")
        return default

def validate_port(port_str: Optional[str]) -> int:
    """
    Validates and parses port configuration strings to integers.
    Defaults to 8080 if input is invalid or out of range.
    """
    default_port = 8080
    try:
        if port_str is None:
            return default_port
        
        port = int(port_str)
        if 1 <= port <= 65535:
            return port
        
        logger.warning(f"port {port} out of valid range, defaulting")
        return default_port
    except (ValueError, TypeError):
        logger.warning("invalid port format, reverting to default")
        return default_port

# Configuration dictionary construction
APP_SETTINGS: Dict[str, Any] = {
    "port": validate_port(os.getenv("APP_PORT")),
    "environment": load_config_value("APP_ENV", "production"),
    "timeout": int(load_config_value("REQUEST_TIMEOUT", 30))
}