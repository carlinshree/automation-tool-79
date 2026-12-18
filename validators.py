import re
from typing import Any

class ValidationError(Exception):
    """Custom exception for input validation failures."""
    pass

def validate_payload(data: dict) -> bool:
    """Ensures input dictionary has required keys and valid formats."""
    required_keys = {"task_id", "payload_type", "data_content"}
    
    # Verify existence of required keys
    if not all(key in data for key in required_keys):
        raise ValidationError(f"Missing one of required keys: {required_keys}")
    
    # Validate task_id format (alphanumeric only)
    if not re.match(r"^[a-zA-Z0-9_-]+$", str(data["task_id"])):
        raise ValidationError("Invalid task_id format detected")
        
    # Validate payload_type enum
    valid_types = ["process", "archive", "report"]
    if data["payload_type"] not in valid_types:
        raise ValidationError(f"payload_type must be one of {valid_types}")
        
    # Verify data_content is non-empty string or dict
    content = data["data_content"]
    if not isinstance(content, (str, dict)) or not content:
        raise ValidationError("data_content must be a non-empty string or dictionary")
        
    return True