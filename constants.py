DEFAULT_ENCODING = "utf-8"
DEFAULT_TIMEOUT = 30
MAX_RETRIES = 3
SUPPORTED_FORMATS = ["json", "csv", "txt"]
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
CONFIG_FILE_NAME = "config.json"
TEMP_DIR_NAME = ".tmp_automation"
ERROR_CODES = {
    "SUCCESS": 0,
    "GENERAL_ERROR": 1,
    "INVALID_CONFIG": 2,
    "FILE_NOT_FOUND": 3,
    "TIMEOUT_ERROR": 4,
}
BATCH_SIZE = 100
