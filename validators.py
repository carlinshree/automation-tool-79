import re
from typing import Any, Dict, List, Optional


def validate_string(value: Any, min_length: int = 1, max_length: Optional[int] = None) -> bool:
    """Validate that a value is a string within specified length bounds."""
    if not isinstance(value, str):
        return False
    if len(value) < min_length:
        return False
    if max_length is not None and len(value) > max_length:
        return False
    return True


def validate_email(email: str) -> bool:
    """Validate email address format using a standard regex pattern."""
    if not isinstance(email, str):
        return False
    pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    return bool(re.match(pattern, email))


def validate_dict_keys(data: Dict[str, Any], required_keys: List[str]) -> bool:
    """Ensure all required keys are present in the provided dictionary."""
    if not isinstance(data, dict):
        return False
    return all(key in data for key in required_keys)


def sanitize_input(value: str) -> str:
    """Remove leading/trailing whitespace and dangerous HTML characters."""
    if not isinstance(value, str):
        return ""
    cleaned = value.strip()
    cleaned = cleaned.replace("<", "&lt;").replace(">", "&gt;")
    return cleaned
