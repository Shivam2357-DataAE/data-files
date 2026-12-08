import logging
import os

def get_logger(logpath):
    os.makedirs(logpath, exist_ok=True)
    logger = logging.getLogger("retailpipeline")
    logger.setLevel(logging.INFO)
    if not logger.handlers:
        handler = logging.FileHandler(os.path.join(logpath, "retailpipeline.log"))
        formatter = logging.Formatter("%(asctime)s  - %(levelname)s - %(message)s")
        handler.setFormatter(formatter)
        logger.addHandler(handler)
    return logger
