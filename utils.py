import json
import os
from typing import Any, Dict, List, Optional


def load_json_config(file_path: str) -> Dict[str, Any]:
    """Load and parse a JSON configuration file from the given path.

    Args:
        file_path: The filesystem path to the JSON file.

    Returns:
        A dictionary containing the parsed JSON data.

    Raises:
        FileNotFoundError: If the config file does not exist.
        json.JSONDecodeError: If the file contains invalid JSON.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Configuration file not found: {file_path}")
    
    with open(file_path, "r", encoding="utf-8") as file_handle:
        return json.load(file_handle)


def sanitize_string_list(items: List[Any]) -> List[str]:
    """Convert a list of arbitrary items into a clean list of stripped strings.

    Args:
        items: A list containing items of any type.

    Returns:
        A list of non-empty string representations, stripped of whitespace.
    """
    sanitized: List[str] = []
    for item in items:
        if item is not None:
            text_value = str(item).strip()
            if text_value:
                sanitized.append(text_value)
    return sanitized


def resolve_environment_variable(key: str, default: Optional[str] = None) -> Optional[str]:
    """Retrieve an environment variable with an optional fallback default.

    Args:
        key: The name of the environment variable.
        default: The fallback value if the variable is not set.

    Returns:
        The string value of the environment variable or the default value.
    """
    return os.environ.get(key, default)
