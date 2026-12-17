import os
from typing import Any, Dict

DEFAULT_CONFIG: Dict[str, Any] = {
    "app_name": "automation-tool-79",
    "timeout": 30,
    "retries": 3,
    "log_level": "INFO",
    "output_dir": "./output",
}

def load_configuration(custom_config: Dict[str, Any] = None) -> Dict[str, Any]:
    """Load configuration by merging defaults with environment variables and custom overrides."""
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

class ConfigManager:
    """Manages application configuration lifecycle."""
    def __init__(self, initial_config: Dict[str, Any] = None):
        self._config = load_configuration(initial_config)
        
    def get(self, key: str, default: Any = None) -> Any:
        return self._config.get(key, default)
        
    def set(self, key: str, value: Any) -> None:
        self._config[key] = value
        
    def all(self) -> Dict[str, Any]:
        return self._config.copy()
