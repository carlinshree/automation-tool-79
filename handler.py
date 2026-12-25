import logging
import sys
from typing import Any, Callable, Dict, Optional

logger = logging.getLogger("automation-tool-79")

class AutomationError(Exception):
    """Base exception for automation-tool-79 execution errors."""
    pass

def safe_execute(task_name: str, func: Callable[..., Any], *args: Any, **kwargs: Any) -> Optional[Any]:
    """Execute a given callable with robust error handling for edge cases."""
    try:
        if not callable(func):
            raise TypeError(f"Task '{task_name}' is not a callable function")
        
        logger.info(f"Starting execution of task: {task_name}")
        result = func(*args, **kwargs)
        logger.info(f"Successfully completed task: {task_name}")
        return result

    except TypeError as te:
        logger.error(f"Type error in task '{task_name}': {te}")
        raise AutomationError(f"Invalid argument type for {task_name}") from te

    except KeyError as ke:
        logger.error(f"Missing required key in task '{task_name}': {ke}")
        raise AutomationError(f"Configuration or data key missing in {task_name}") from ke

    except ValueError as ve:
        logger.error(f"Value error in task '{task_name}': {ve}")
        raise AutomationError(f"Invalid value encountered in {task_name}") from ve

    except Exception as exc:
        logger.critical(f"Unexpected critical failure in task '{task_name}': {exc}", exc_info=True)
        print(f"Critical error during {task_name}: {exc}", file=sys.stderr)
        return None
