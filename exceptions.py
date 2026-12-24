class AutomationError(Exception):
    """Base exception for all automation-tool-79 operations."""
    pass

class ConfigurationError(AutomationError):
    """Raised when configuration values are missing or invalid."""
    pass

class ProcessingError(AutomationError):
    """Raised when data processing fails unexpectedly."""
    pass

class ValidationError(AutomationError):
    """Raised when input data does not meet schema requirements."""
    pass

class ResourceNotFoundError(AutomationError):
    """Raised when a required resource is missing."""
    pass

class TimeoutError(AutomationError):
    """Raised when an operation exceeds execution limits."""
    pass

def handle_exception(e: Exception) -> str:
    """Standardized exception formatting for logs."""
    if isinstance(e, AutomationError):
        return f"[{e.__class__.__name__}] {str(e)}"
    return f"[UnexpectedError] {str(e)}"