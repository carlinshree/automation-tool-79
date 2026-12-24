import re
from typing import Any, Dict, Optional

def validate_email(email: str) -> bool:
    """checks if string matches standard email pattern"""
    pattern = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
    return bool(re.match(pattern, email))

def sanitize_dict(data: Dict[str, Any]) -> Dict[str, Any]:
    """removes null values and strips string keys"""
    return {k.strip(): v for k, v in data.items() if v is not None}

def ensure_list(item: Any) -> list:
    """coerces input into a list format"""
    if item is None:
        return []
    return item if isinstance(item, list) else [item]

def is_valid_payload(data: Dict[str, Any], required_keys: list) -> bool:
    """verifies all mandatory keys exist in dict"""
    if not isinstance(data, dict):
        return False
    return all(key in data for key in required_keys)
