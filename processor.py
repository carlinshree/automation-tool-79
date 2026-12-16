import logging

def validate_input(data):
    """Validate core payload structure and types."""
    if not isinstance(data, dict):
        raise ValueError("payload must be a dictionary")
    if "id" not in data or not isinstance(data["id"], int):
        raise ValueError("missing or invalid integer id")
    return True

def run_processing_loop(items):
    """Execute main loop with input validation."""
    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger(__name__)

    for item in items:
        try:
            if validate_input(item):
                logger.info(f"processing item {item['id']}")
                # Actual business logic follows here
        except (ValueError, TypeError) as e:
            logger.error(f"validation failed: {e}")
            continue

if __name__ == "__main__":
    sample_data = [{"id": 1}, {"id": "invalid"}, {"id": 2}]
    run_processing_loop(sample_data)