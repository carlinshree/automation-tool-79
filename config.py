import json
import os
from typing import Any, Dict

DEFAULT_CONFIG: Dict[str, Any] = {
    "log_level": "INFO",
    "max_retries": 3,
    "timeout_seconds": 30,
    "output_dir": "./output",
    "dry_run": False
}

def load_configuration(config_path: str = "config.json") -> Dict[str, Any]:
    """Load configuration from file, falling back to default values."""
    config = DEFAULT_CONFIG.copy()
    
    if not os.path.exists(config_path):
        return config
        
    try:
        with open(config_path, "r", encoding="utf-8") as file:
            user_config = json.load(file)
            if isinstance(user_config, dict):
                config.update(user_config)
    except (json.JSONDecodeError, IOError) as e:
        print(f"Warning: Failed to load {config_path} ({e}), using defaults.")
        
    return config

if __name__ == "__main__":
    active_config = load_configuration()
    print(f"Active configuration: {active_config}")