import json
import os
from typing import Any, Dict

DEFAULT_CONFIG: Dict[str, Any] = {
    "log_level": "INFO",
    "max_retries": 3,
    "timeout_seconds": 30,
    "output_dir": "./output"
}

def load_configuration(config_path: str = "config.json") -> Dict[str, Any]:
    """Load configuration from file, falling back to defaults if not found."""
    config = DEFAULT_CONFIG.copy()
    
    if not os.path.exists(config_path):
        return config
        
    try:
        with open(config_path, "r", encoding="utf-8") as f:
            user_config = json.load(f)
            if isinstance(user_config, dict):
                config.update(user_config)
    except (json.JSONDecodeError, IOError) as e:
        print(f"Warning: Failed to load config from {config_path}: {e}")
        
    return config

def get_config_value(key: str, config_path: str = "config.json") -> Any:
    """Retrieve a single configuration value by key."""
    config = load_configuration(config_path)
    return config.get(key, DEFAULT_CONFIG.get(key))
