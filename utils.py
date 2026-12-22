import json
import os
from typing import Any, Dict, List, Optional

def load_json_file(file_path: str) -> Optional[Dict[str, Any]]:
    """Load and parse a JSON file safely."""
    if not os.path.exists(file_path):
        return None
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return None

def save_json_file(file_path: str, data: Dict[str, Any]) -> bool:
    """Serialize data and write to a JSON file."""
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4)
        return True
    except (TypeError, IOError):
        return False

def flatten_dict(nested_dict: Dict[str, Any], parent_key: str = '', sep: str = '_') -> Dict[str, Any]:
    """Flatten a nested dictionary structure using a separator."""
    items: List[tuple] = []
    
    for k, v in nested_dict.items():
        new_key = f"{parent_key}{sep}{k}" if parent_key else k
        if isinstance(v, dict):
            items.extend(flatten_dict(v, new_key, sep=sep).items())
        else:
            items.append((new_key, v))
            
    return dict(items)

def chunk_list(data_list: List[Any], chunk_size: int) -> List[List[Any]]:
    """Split a list into smaller chunks of specified size."""
    if chunk_size <= 0:
        raise ValueError("Chunk size must be greater than zero.")
    
    return [data_list[i:i + chunk_size] for i in range(0, len(data_list), chunk_size)]
