"""Core automation orchestration module."""

import time
from typing import Any, Dict, List, Optional


class AutomationCore:
    """Manages the execution flow of automation tasks."""

    def __init__(self, config: Optional[Dict[str, Any]] = None) -> None:
        """Initialize the core with optional configuration."""
        self.config: Dict[str, Any] = config or {}
        self.is_running: bool = False
        self.task_history: List[str] = []

    def start_task(self, task_name: str) -> bool:
        """Begin execution of a named automation task."""
        if self.is_running:
            return False
        
        self.is_running = True
        time.sleep(0.1)  # Simulate startup delay
        self.task_history.append(task_name)
        return True

    def stop_task(self) -> bool:
        """Stop the currently running automation task."""
        if not self.is_running:
            return False
        
        time.sleep(0.1)  # Simulate shutdown delay
        self.is_running = False
        return True

    def get_status(self) -> Dict[str, Any]:
        """Retrieve current execution status and history."""
        return {
            "running": self.is_running,
            "history_count": len(self.task_history),
            "last_task": self.task_history[-1] if self.task_history else None
        }


def execute_pipeline(tasks: List[str]) -> Dict[str, Any]:
    """Execute a sequence of automation tasks and return results."""
    core = AutomationCore()
    results: Dict[str, bool] = {}
    
    for task in tasks:
        success = core.start_task(task)
        results[task] = success
        if success:
            core.stop_task()
            
    return {"results": results, "status": core.get_status()}
