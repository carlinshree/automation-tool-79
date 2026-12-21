import time
import functools
import logging
from typing import Callable, Any

logger = logging.getLogger(__name__)

class NetworkRetryError(Exception):
    """Exception raised when network operations exceed retry limits."""
    pass

def retry_on_failure(max_attempts: int = 3, delay: float = 1.0):
    """
    Decorator for retrying functions that raise exceptions.
    
    :param max_attempts: Maximum number of retry attempts.
    :param delay: Time in seconds between retry attempts.
    """
    def decorator(func: Callable):
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            last_exception = None
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exception = e
                    logger.warning(f"Attempt {attempt + 1} failed: {e}")
                    if attempt < max_attempts - 1:
                        time.sleep(delay)
            
            logger.error(f"Max attempts reached. Final error: {last_exception}")
            raise NetworkRetryError(f"Failed after {max_attempts} attempts") from last_exception
        return wrapper
    return decorator