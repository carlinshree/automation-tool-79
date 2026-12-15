import json
from typing import Any, Dict, List, Optional


def deep_merge(base_dict: Dict[str, Any], update_dict: Dict[str, Any]) -> Dict[str, Any]:
    """Recursively merge two dictionaries for configuration handling."""
    result = base_dict.copy()
    for key, value in update_dict.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = deep_merge(result[key], value)
        else:
            result[key] = value
    return result


def safe_load_json(file_path: str, default: Optional[Any] = None) -> Any:
    """Safely load a JSON file with a fallback default value."""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (IOError, json.JSONDecodeError):
        return default if default is not None else {}


def chunk_list(data_list: List[Any], chunk_size: int) -> List[List[Any]]:
    """Split a list into smaller chunks of specified size."""
    if chunk_size <= 0:
        raise ValueError("Chunk size must be greater than zero.")
    return [data_list[i:i + chunk_size] for i in range(0, len(data_list), chunk_size)]


def sanitize_keys(data: Dict[str, Any]) -> Dict[str, Any]:
    """Normalize dictionary keys by converting them to lowercase strings."""
    return {str(k).lower(): v for k, v in data.items()}
