import logging
from typing import Any, Optional

logger = logging.getLogger(__name__)

class AutomationHandler:
    def __init__(self, timeout: int = 30):
        self.timeout = timeout

    def safe_execute(self, func: callable, *args: Any, **kwargs: Any) -> Optional[Any]:
        """Executes a task with integrated error boundary."""
        try:
            return func(*args, **kwargs)
        except ValueError as ve:
            logger.error(f"Invalid input data: {ve}")
        except ConnectionError as ce:
            logger.warning(f"Network connection interrupted: {ce}")
        except TimeoutError:
            logger.error(f"Process exceeded timeout limit of {self.timeout}s")
        except Exception as e:
            logger.critical(f"Unexpected system failure: {type(e).__name__} - {e}")
        return None

    def process_payload(self, data: Any) -> dict:
        """Validates and transforms incoming job data."""
        if not isinstance(data, dict):
            raise ValueError("Payload must be a dictionary")
        
        # Ensure required keys exist to avoid KeyError in downstream processing
        required_keys = {'id', 'task'}
        if not required_keys.issubset(data.keys()):
            raise ValueError(f"Missing required keys: {required_keys - data.keys()}")
            
        return {
            "status": "processed",
            "task_id": data.get("id"),
            "payload": data.get("task")
        }