from typing import Final, Dict, List

# Configuration settings for automation-tool-79
DEFAULT_TIMEOUT: Final[int] = 30
MAX_RETRIES: Final[int] = 3

# Supported environment types
ENV_PRODUCTION: Final[str] = "prod"
ENV_DEVELOPMENT: Final[str] = "dev"

# Error message mapping for logging
ERROR_MESSAGES: Final[Dict[int, str]] = {
    404: "Resource not found",
    500: "Internal server error",
    503: "Service unavailable"
}

# Supported file extensions for processing
SUPPORTED_EXTENSIONS: Final[List[str]] = [".json", ".yaml", ".yml"]

def get_timeout_settings() -> int:
    """Retrieve the default timeout value for connections.

    Returns:
        int: Timeout in seconds.
    """
    return DEFAULT_TIMEOUT

def validate_environment(env: str) -> bool:
    """Validate if the provided environment string is supported.

    Args:
        env: The environment name to validate.

    Returns:
        bool: True if environment is valid, False otherwise.
    """
    return env in [ENV_PRODUCTION, ENV_DEVELOPMENT]