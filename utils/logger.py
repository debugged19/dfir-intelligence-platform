# utils/logger.py
import logging

def get_logger():
    """
    Returns a centralized logger for the DFIR platform.
    """
    logger = logging.getLogger("DFIR")
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            "[%(asctime)s] %(levelname)s - %(message)s"
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger
