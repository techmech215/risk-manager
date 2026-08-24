import os
import logging
from logging.handlers import RotatingFileHandler
from app.core.config import settings

LOGGER_PATH = getattr(settings, "LOGGER_PATH", "logs/app.log")


def setup_logger(name: str = "app_logger") -> logging.Logger:
    """Configures a rotating file logger and stream handler using LOGGER_PATH."""
    log_dir = os.path.dirname(LOGGER_PATH)
    if log_dir and not os.path.exists(log_dir):
        os.makedirs(log_dir, exist_ok=True)

    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    if logger.hasHandlers():
        logger.handlers.clear()

    formatter = logging.Formatter(
        fmt="%(asctime)s - %(levelname)s - [%(filename)s:%(lineno)d] - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    file_handler = RotatingFileHandler(
        filename=LOGGER_PATH,
        maxBytes=10 * 1024 * 1024,
        backupCount=5,
        encoding="utf-8",
    )
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    return logger


logger = setup_logger()
