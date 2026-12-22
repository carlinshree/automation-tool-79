import functools
import time
import logging
from typing import Callable, Any

# Configure logger for core operations
logger = logging.getLogger('automation-tool-79.core')

CACHE_SIZE = 128

def memoize_performance(func: Callable) -> Callable:
    """Decorator to cache results of expensive computations."""
    @functools.lru_cache(maxsize=CACHE_SIZE)
    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        return func(*args, **kwargs)
    return wrapper

@memoize_performance
def process_data_heavy(data_input: int) -> int:
    """Simulate high-latency processing task."""
    time.sleep(0.5)
    return data_input * 2

class DataProcessor:
    def __init__(self, batch_size: int = 10):
        self.batch_size = batch_size

    def run_batch(self, inputs: list[int]) -> list[int]:
        """Process batches with cached lookups to improve speed."""
        results = []
        for item in inputs:
            results.append(process_data_heavy(item))
        logger.info(f'processed batch of {len(inputs)} items')
        return results