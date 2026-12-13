import os
from typing import Any, Dict, List


def validate_path(path: str) -> bool:
    """Validate that a file path exists and is readable."""
    if not path or not isinstance(path, str):
        return False
    return os.path.exists(path) and os.access(path, os.R_OK)


def validate_config(config: Dict[str, Any], required_keys: List[str]) -> bool:
    """Ensure all required keys are present and non-empty in config."""
    if not isinstance(config, dict):
        return False
    
    for key in required_keys:
        if key not in config or config[key] is None:
            return False
            
        if isinstance(config[key], str) and not config[key].strip():
            return False
            
    return True


def validate_port(port: Any) -> bool:
    """Validate network port number range."""
    try:
        port_num = int(port)
        return 0 < port_num <= 65535
    except (ValueError, TypeError):
        return False
