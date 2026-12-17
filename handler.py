from typing import Dict, Any, Optional
import logging

logger = logging.getLogger(__name__)

class AutomationHandler:
    """Handles execution of general automation tasks."""
    
    def __init__(self, config: Dict[str, Any]) -> None:
        """Initialize the handler with configuration settings."""
        self.config: Dict[str, Any] = config
        self.is_active: bool = False

    def start(self) -> None:
        """Activate the automation handler."""
        self.is_active = True
        logger.info("Automation handler started successfully.")

    def stop(self) -> None:
        """Deactivate the automation handler."""
        self.is_active = False
        logger.info("Automation handler stopped.")

    def process_task(self, task_name: str, payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Process a specific automation task with an optional payload."""
        if not self.is_active:
            raise RuntimeError("Handler must be started before processing tasks.")
        
        data = payload or {}
        logger.debug(f"Processing task '{task_name}' with data: {data}")
        
        result = {
            "task": task_name,
            "status": "success",
            "processed_items": len(data)
        }
        
        return result

def create_handler(config: Dict[str, Any]) -> AutomationHandler:
    """Factory function to create an AutomationHandler instance."""
    return AutomationHandler(config)