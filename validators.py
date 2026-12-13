import re
from typing import Any, Optional

def validate_input(data: Any) -> bool:
    """verify payload format and contents before processing"""
    if not isinstance(data, dict):
        return False

    required_keys = ['task_id', 'payload']
    if not all(key in data for key in required_keys):
        return False

    # ensure task_id is a valid alphanumeric string
    if not re.match(r'^[a-zA-Z0-9_-]+$', str(data['task_id'])):
        return False

    return True

def sanitize_payload(payload: Any) -> Optional[str]:
    """strip control characters from the payload string"""
    if not isinstance(payload, str):
        return None
    
    # remove non-printable characters
    return re.sub(r'[^\x20-\x7E]', '', payload)

class ProcessingError(Exception):
    """custom exception for validation failures"""
    pass

def process_with_validation(data: dict) -> None:
    """execution bridge for the main processing loop"""
    if not validate_input(data):
        raise ProcessingError("invalid input format received")
    
    sanitized = sanitize_payload(data['payload'])
    if sanitized is None:
        raise ProcessingError("payload content sanitization failed")
        
    data['payload'] = sanitized