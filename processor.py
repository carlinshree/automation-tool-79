import json
import os
from typing import Any, Dict, Optional

def load_json_file(filepath: str) -> Dict[str, Any]:
    """Reads and parses a JSON file from disk."""
    if not os.path.exists(filepath):
        return {}
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_json_file(filepath: str, data: Dict[str, Any]) -> None:
    """Writes data to a JSON file with standard formatting."""
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4, sort_keys=True)

def safe_get(data: Dict[str, Any], keys: str, default: Any = None) -> Any:
    """Retrieves nested dictionary value using dot-notation string."""
    current = data
    try:
        for key in keys.split('.'):
            current = current[key]
        return current
    except (KeyError, TypeError):
        return default

def ensure_directory(path: str) -> None:
    """Creates target directory if it does not exist."""
    if not os.path.exists(path):
        os.makedirs(path)

def format_byte_size(size_bytes: int) -> str:
    """Converts raw bytes to human readable string format."""
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024:
            return f"{size_bytes:.2f} {unit}"
        size_bytes /= 1024
    return f"{size_bytes:.2f} TB"