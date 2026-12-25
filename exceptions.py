class AutomationError(Exception):
    """Base exception for automation-tool-79."""
    pass

class PerformanceThresholdExceeded(AutomationError):
    """Raised when core module operations exceed latency targets."""
    def __init__(self, operation: str, duration: float):
        self.message = f"Operation {operation} took {duration:.4f}s"
        super().__init__(self.message)

class ResourceExhaustionError(AutomationError):
    """Raised during memory or connection pool pressure."""
    pass

def validate_performance(duration: float, threshold: float = 0.5):
    """
    Check execution time against a defined threshold.
    
    Args:
        duration: Actual execution time in seconds
        threshold: Maximum allowed time in seconds
    """
    if duration > threshold:
        raise PerformanceThresholdExceeded("core_process", duration)

class ErrorFactory:
    """Factory for standardized exception handling in core module."""
    @staticmethod
    def raise_resource_error(details: str):
        raise ResourceExhaustionError(f"Critical resource failure: {details}")