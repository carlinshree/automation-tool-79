"""
Custom exception classes for automation-tool-79.
Provides a structured error hierarchy for the entire application.
"""

class AutomationError(Exception):
    """Base class for all exceptions raised by the automation tool."""
    def __init__(self, message: str = "An unexpected automation error occurred"):
        self.message = message
        super().__init__(self.message)

class ConfigurationError(AutomationError):
    """Raised when there is an error in the tool configuration or environment variables."""
    pass

class ValidationError(AutomationError):
    """Raised when input data or parameters fail validation checks."""
    pass

class ProcessingError(AutomationError):
    """Raised during the execution of a core processing task."""
    def __init__(self, task_id: str, message: str):
        self.task_id = task_id
        full_msg = f"Task [{task_id}] failed: {message}"
        super().__init__(full_msg)

class ResourceNotFoundError(AutomationError):
    """Raised when a required file, directory, or network resource is missing."""
    def __init__(self, resource_name: str):
        self.resource_name = resource_name
        super().__init__(f"Resource not found: {resource_name}")

class HandlerTimeoutError(AutomationError):
    """Raised when a specific handler execution exceeds the allowed duration."""
    pass

class APIConnectionError(AutomationError):
    """Raised when external service calls fail due to connectivity or status codes."""
    def __init__(self, status_code: int, endpoint: str):
        self.status_code = status_code
        self.endpoint = endpoint
        super().__init__(f"API request to {endpoint} failed with status {status_code}")