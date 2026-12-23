import json
from typing import Any, Dict, List, Union

class DataProcessor:
    """Handles basic transformation and cleaning of structured data."""

    @staticmethod
    def flatten_dict(data: Dict[str, Any], parent_key: str = '', sep: str = '_') -> Dict[str, Any]:
        """Recursively flattens a nested dictionary structure into a single level."""
        items = []
        for k, v in data.items():
            new_key = f"{parent_key}{sep}{k}" if parent_key else k
            if isinstance(v, dict):
                items.extend(DataProcessor.flatten_dict(v, new_key, sep=sep).items())
            elif isinstance(v, list):
                for i, element in enumerate(v):
                    list_key = f"{new_key}{sep}{i}"
                    if isinstance(element, dict):
                        items.extend(DataProcessor.flatten_dict(element, list_key, sep=sep).items())
                    else:
                        items.append((list_key, element))
            else:
                items.append((new_key, v))
        return dict(items)

    @staticmethod
    def clean_nested_nulls(data: Union[Dict, List]) -> Union[Dict, List]:
        """Removes None values from nested dictionaries and lists."""
        if isinstance(data, dict):
            return {k: DataProcessor.clean_nested_nulls(v) for k, v in data.items() if v is not None}
        elif isinstance(data, list):
            return [DataProcessor.clean_nested_nulls(v) for v in data if v is not None]
        return data

    @staticmethod
    def safe_json_dump(data: Any, indent: int = 4) -> str:
        """Converts object to JSON string while handling non-serializable objects."""
        try:
            return json.dumps(data, indent=indent, default=str)
        except (TypeError, ValueError) as e:
            return f"Serialization error: {str(e)}"