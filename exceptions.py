class AutomationError(Exception):
    """Base exception for all automation-tool-79 errors."""
    pass


class ConfigurationError(AutomationError):
    """Raised when configuration is invalid or missing."""
    def __init__(self, key: str, message: str = "Invalid configuration"):
        self.key = key
        self.message = f"{message}: '{key}'"
        super().__init__(self.message)


class ValidationError(AutomationError):
    """Raised when data validation fails."""
    def __init__(self, field: str, reason: str):
        self.field = field
        self.reason = reason
        super().__init__(f"Validation failed for '{field}': {reason}")


class ExecutionError(AutomationError):
    """Raised when a core operation fails during execution."""
    def __init__(self, task_name: str, details: str):
        self.task_name = task_name
        self.details = details
        super().__init__(f"Task '{task_name}' failed: {details}")


class RetryableOperationError(ExecutionError):
    """Raised when an operation fails but can be safely retried."""
    pass
