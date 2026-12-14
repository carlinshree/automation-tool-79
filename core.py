import json
import logging
from typing import Any, Optional

logger = logging.getLogger(__name__)

def sanitize_data(data: Any) -> Any:
    """Recursively ensures data is JSON serializable."""
    if isinstance(data, dict):
        return {str(k): sanitize_data(v) for k, v in data.items()}
    if isinstance(data, list):
        return [sanitize_data(i) for i in data]
    if isinstance(data, (str, int, float, bool)):
        return data
    return str(data)

def safe_load_json(file_path: str) -> Optional[dict]:
    """Safely reads and parses a JSON file."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError) as e:
        logger.error(f"Failed to process {file_path}: {e}")
        return None

def batch_process(items: list, chunk_size: int = 100):
    """Generator for splitting large lists into chunks."""
    for i in range(0, len(items), chunk_size):
        yield items[i : i + chunk_size]

class DataHandler:
    """Utility class for general automation data tasks."""
    @staticmethod
    def format_for_log(data: Any) -> str:
        """Converts object to clean string for logging."""
        try:
            return json.dumps(sanitize_data(data), indent=2)
        except Exception:
            return str(data)