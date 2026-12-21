import time
import functools
import logging

# Configure basic logger for automation-tool-79
logger = logging.getLogger(__name__)

def retry_on_failure(max_retries=3, delay=1.0, backoff=2.0):
    """
    Decorator to retry network-bound operations with exponential backoff.
    
    Args:
        max_retries: Maximum number of attempts before raising exception.
        delay: Initial sleep duration in seconds.
        backoff: Multiplier for delay after each failed attempt.
    """
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            current_delay = delay
            last_exception = None
            
            for attempt in range(max_retries):
                try:
                    return func(*args, **kwargs)
                except (ConnectionError, TimeoutError) as e:
                    last_exception = e
                    logger.warning(f"Attempt {attempt + 1} failed: {e}. Retrying in {current_delay}s...")
                    time.sleep(current_delay)
                    current_delay *= backoff
            
            logger.error(f"Max retries reached. Final exception: {last_exception}")
            raise last_exception
        return wrapper
    return decorator