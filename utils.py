import os
import json
import datetime
from typing import Any, Dict, Optional

def load_json(filepath: str) -> Dict[str, Any]:
    """Loads data from a JSON file safely."""
    if not os.path.exists(filepath):
        return {}
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return {}

def save_json(data: Dict[str, Any], filepath: str) -> bool:
    """Saves a dictionary to a formatted JSON file."""
    try:
        directory = os.path.dirname(filepath)
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4)
        return True
    except (IOError, OSError):
        return False

def get_env_bool(key: str, default: bool = False) -> bool:
    """Retrieves an environment variable and casts it to a boolean."""
    value = os.getenv(key, str(default)).lower()
    return value in ('true', '1', 't', 'y', 'yes')

def get_timestamp(compact: bool = False) -> str:
    """Returns a formatted current timestamp string."""
    fmt = "%Y%m%d_%H%M%S" if compact else "%Y-%m-%d %H:%M:%S"
    return datetime.datetime.now().strftime(fmt)

def ensure_dir(path: str) -> str:
    """Creates a directory if it does not exist and returns the path."""
    if not os.path.exists(path):
        os.makedirs(path, exist_ok=True)
    return path