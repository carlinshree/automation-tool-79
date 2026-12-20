import json
import os
import time
from typing import Any, Dict, Optional

def read_json_file(path: str) -> Optional[Dict[str, Any]]:
    """Safe parsing of configuration or data files."""
    try:
        if os.path.exists(path):
            with open(path, 'r', encoding='utf-8') as f:
                return json.load(f)
    except (json.JSONDecodeError, IOError):
        return None
    return None

def write_json_file(path: str, data: Dict[str, Any]) -> bool:
    """Atomically save data to disk."""
    try:
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4)
        return True
    except IOError:
        return False

def get_timestamp() -> str:
    """ISO 8601 formatted current system time."""
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())

def ensure_directory(path: str) -> None:
    """Creation of missing path directories."""
    if not os.path.exists(path):
        os.makedirs(path)

def validate_keys(data: Dict[str, Any], required: list) -> bool:
    """Verification of dictionary schema integrity."""
    return all(key in data for key in required)