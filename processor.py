import logging

logger = logging.getLogger('automation-tool-79')

class ProcessingError(Exception):
    pass

def safe_execute(func, *args, **kwargs):
    try:
        return func(*args, **kwargs)
    except KeyError as e:
        logger.error(f'Missing required configuration key: {e}')
        raise ProcessingError(f'Configuration error: {e}') from e
    except ValueError as e:
        logger.error(f'Invalid value encountered: {e}')
        raise ProcessingError(f'Data validation error: {e}') from e
    except TypeError as e:
        logger.error(f'Type mismatch during execution: {e}')
        raise ProcessingError(f'Type error: {e}') from e
    except Exception as e:
        logger.exception(f'Unexpected error in {func.__name__}: {e}')
        raise ProcessingError(f'Critical failure: {e}') from e

def process_batch(items, processor_func):
    results = []
    errors = []
    
    if not isinstance(items, list):
        logger.warning('Items payload is not a list, converting to single item list')
        items = [items]
        
    for index, item in enumerate(items):
        try:
            if item is None:
                raise ValueError(f'Item at index {index} is null')
            result = processor_func(item)
            results.append(result)
        except Exception as e:
            logger.warning(f'Skipping item at index {index} due to error: {e}')
            errors.append({'index': index, 'error': str(e)})
            
    return {'results': results, 'errors': errors}