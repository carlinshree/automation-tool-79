import json
import logging
from typing import Any, Optional, Dict

# Configure basic logging for data operations
logger = logging.getLogger('automation-tool-79')

def safe_json_load(data: str) -> Optional[Dict[str, Any]]:
    """Parses a string into a dictionary safely."""
    try:
        return json.loads(data)
    except (json.JSONDecodeError, TypeError) as e:
        logger.error(f"Failed to parse JSON input: {e}")
        return None

def clean_data_dict(data: Dict[str, Any]) -> Dict[str, Any]:
    """Removes null values from a dictionary."""
    return {k: v for k, v in data.items() if v is not None}

def format_log_entry(level: str, message: str) -> str:
    """Generates a standard log message string."""
    return f"[{level.upper()}] - {message}"

if __name__ == '__main__':
    # Example usage for verification
    sample = '{"id": 1, "status": null}'
    parsed = safe_json_load(sample)
    if parsed:
        cleaned = clean_data_dict(parsed)
        print(f"Processed data: {cleaned}")