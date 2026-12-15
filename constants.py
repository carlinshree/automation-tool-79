import os
import logging

# Application-wide default configuration constants
MAX_RETRIES = 3
TIMEOUT_SECONDS = 30
DEFAULT_ENCODING = 'utf-8'

# Path and environment configuration
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_LEVEL = logging.INFO

# Error handling constants for edge cases
VALID_STATUS_CODES = {200, 201, 204}
MIN_PAYLOAD_SIZE = 1
MAX_PAYLOAD_SIZE = 10 * 1024 * 1024  # 10MB limit

# Retry backoff multipliers
BACKOFF_FACTOR = 2

def get_environment_config(key: str, default: str = None) -> str:
    """
    Retrieves environment configuration with fallback handling.
    Ensures application robustness during missing configuration scenarios.
    """
    try:
        return os.getenv(key, default) if os.getenv(key) else default
    except Exception:
        return default

# System supported modes
SUPPORTED_MODES = ['async', 'sync', 'batch']

# Time formatting constants
ISO_TIMESTAMP_FORMAT = '%Y-%m-%dT%H:%M:%SZ'