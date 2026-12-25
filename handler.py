import sys
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def validate_input(data):
    if not isinstance(data, dict):
        raise TypeError("Input data must be a dictionary")
    
    required_keys = ['task_id', 'action', 'payload']
    for key in required_keys:
        if key not in data:
            raise ValueError(f"Missing required key: {key}")
            
    if not isinstance(data['task_id'], (int, str)):
        raise TypeError("Field 'task_id' must be an integer or string")
        
    if not isinstance(data['action'], str) or not data['action'].strip():
        raise ValueError("Field 'action' must be a non-empty string")
        
    return True

def process_items(items):
    logger.info(f"Starting processing loop for {len(items)} items")
    processed_count = 0
    
    for index, item in enumerate(items):
        try:
            logger.debug(f"Validating item index {index}")
            validate_input(item)
            
            # Execute core processing logic for valid item
            logger.info(f"Successfully processed task {item.get('task_id')}")
            processed_count += 1
            
        except (TypeError, ValueError) as e:
            logger.error(f"Validation failed for item index {index}: {e}")
        except Exception as e:
            logger.critical(f"Unexpected error processing item index {index}: {e}")
            
    logger.info(f"Completed processing loop. Successfully handled {processed_count}/{len(items)} items.")
    return processed_count

if __name__ == '__main__':
    sample_input = [
        {'task_id': 101, 'action': 'sync', 'payload': {}},
        {'task_id': '102', 'action': 'backup', 'payload': {'path': '/tmp'}},
        {'task_id': 103, 'action': '', 'payload': {}}, # Invalid action
        {'missing_key': True} # Missing required keys
    ]
    process_items(sample_input)
