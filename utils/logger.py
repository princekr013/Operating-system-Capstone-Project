
import logging
import os

os.makedirs("outputs/logs", exist_ok=True)

logging.basicConfig(
    filename="outputs/logs/activity.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    force=True
)

def log_info(message):
    logging.info(message)

def log_warning(message):
    logging.warning(message)

def log_error(message):
    logging.error(message)
