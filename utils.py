import json
import os
from typing import Any, Dict, List, Union


def load_json_file(file_path: str) -> Union[Dict[str, Any], List[Any]]:
    """Load and parse a JSON file safely."""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")
    
    with open(file_path, 'r', encoding='utf-8') as f:
        try:
            return json.load(f)
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON format in {file_path}: {e}")


def save_json_file(file_path: str, data: Union[Dict[str, Any], List[Any]], indent: int = 4) -> None:
    """Serialize and save data to a JSON file."""
    directory = os.path.dirname(file_path)
    if directory and not os.path.exists(directory):
        os.makedirs(directory, exist_ok=True)
        
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=indent, ensure_ascii=False)


def flatten_dict(nested_dict: Dict[str, Any], parent_key: str = '', sep: str = '.') -> Dict[str, Any]:
    """Flatten a nested dictionary using a specific separator."""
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
        raise ValueError("Chunk size must be greater than zero")
        
    return [data_list[i:i + chunk_size] for i in range(0, len(data_list), chunk_size)]
