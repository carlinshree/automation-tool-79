import os
from typing import Any, Dict

DEFAULT_CONFIG: Dict[str, Any] = {
    "app_name": "automation-tool-79",
    "timeout": 30,
    "retries": 3,
    "log_level": "INFO",
    "output_dir": "./output"
}

def load_configuration(custom_config: Dict[str, Any] = None) -> Dict[str, Any]:
    """Load configuration by merging defaults with environment variables and custom inputs."""
    config = DEFAULT_CONFIG.copy()
    
    for key in config:
        env_key = f"{config['app_name']}_{key}".upper()
        if env_key in os.environ:
            val = os.environ[env_key]
            if isinstance(config[key], int):
                val = int(val)
            config[key] = val
            
    if custom_config:
        config.update(custom_config)
        
    return config

active_config = load_configuration()
