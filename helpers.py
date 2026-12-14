import functools
import time
from typing import Callable, Any

def memoize_with_ttl(ttl_seconds: int = 300):
    """Cache function results with a time-to-live duration."""
    def decorator(func: Callable):
        cache = {}

        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            key = (args, frozenset(kwargs.items()))
            now = time.time()
            if key in cache:
                result, timestamp = cache[key]
                if now - timestamp < ttl_seconds:
                    return result
            
            result = func(*args, **kwargs)
            cache[key] = (result, now)
            return result
        return wrapper
    return decorator

def batch_process(items: list, batch_size: int = 100):
    """Generator to yield chunks for memory-efficient iteration."""
    for i in range(0, len(items), batch_size):
        yield items[i:i + batch_size]

def timing_decorator(func: Callable):
    """Log execution time for performance monitoring."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        duration = time.perf_counter() - start
        # In production, integrate with logger.info
        return result
    return wrapper