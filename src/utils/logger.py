"""
=========================================================
LabVisionAI
Application Logger

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Centralized logging utility.
=========================================================
"""

import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

from config import (
    APP_LOG,
    ERROR_LOG,
    TRAINING_LOG,
    INFERENCE_LOG,
)


class Logger:
    """Application logger."""

    _loggers = {}

    @staticmethod
    def _create_logger(
        name: str,
        log_file: Path,
        level: int = logging.INFO,
    ) -> logging.Logger:

        if name in Logger._loggers:
            return Logger._loggers[name]

        logger = logging.getLogger(name)
        logger.setLevel(level)

        if logger.handlers:
            return logger

        formatter = logging.Formatter(
            fmt=(
                "%(asctime)s | "
                "%(levelname)-8s | "
                "%(name)s | "
                "%(message)s"
            ),
            datefmt="%Y-%m-%d %H:%M:%S",
        )

        file_handler = RotatingFileHandler(
            filename=log_file,
            maxBytes=10 * 1024 * 1024,
            backupCount=5,
            encoding="utf-8",
        )

        file_handler.setFormatter(formatter)

        logger.addHandler(file_handler)

        Logger._loggers[name] = logger

        return logger

    @staticmethod
    def app() -> logging.Logger:
        return Logger._create_logger(
            "Application",
            APP_LOG,
        )

    @staticmethod
    def error() -> logging.Logger:
        return Logger._create_logger(
            "Error",
            ERROR_LOG,
            logging.ERROR,
        )

    @staticmethod
    def training() -> logging.Logger:
        return Logger._create_logger(
            "Training",
            TRAINING_LOG,
        )

    @staticmethod
    def inference() -> logging.Logger:
        return Logger._create_logger(
            "Inference",
            INFERENCE_LOG,
        )


app_logger = Logger.app()
error_logger = Logger.error()
training_logger = Logger.training()
inference_logger = Logger.inference()