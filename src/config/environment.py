"""
=========================================================
LabVisionAI
Environment Configuration

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Loads and validates environment variables used by the
application.

This module should ONLY contain environment-specific
configuration.

=========================================================
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# --------------------------------------------------------
# Load .env file
# --------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parents[2]
ENV_FILE = BASE_DIR / ".env"

load_dotenv(ENV_FILE)


# ========================================================
# Environment Class
# ========================================================

class Environment:

    @staticmethod
    def get(key: str, default=None):
        """
        Returns an environment variable.
        """
        return os.getenv(key, default)

    @staticmethod
    def get_bool(key: str, default=False):
        """
        Returns boolean environment variable.
        """

        value = os.getenv(key)

        if value is None:
            return default

        return value.lower() in (
            "1",
            "true",
            "yes",
            "on"
        )

    @staticmethod
    def get_int(key: str, default=0):
        """
        Returns integer environment variable.
        """

        try:
            return int(os.getenv(key, default))
        except ValueError:
            return default

    @staticmethod
    def get_float(key: str, default=0.0):
        """
        Returns float environment variable.
        """

        try:
            return float(os.getenv(key, default))
        except ValueError:
            return default


# ========================================================
# Application
# ========================================================

APP_ENV = Environment.get("APP_ENV", "development")

DEBUG = Environment.get_bool("DEBUG", True)

SECRET_KEY = Environment.get(
    "SECRET_KEY",
    "CHANGE_ME_IN_PRODUCTION"
)

HOST = Environment.get(
    "HOST",
    "localhost"
)

PORT = Environment.get_int(
    "PORT",
    8501
)


# ========================================================
# Database
# ========================================================

DATABASE_URL = Environment.get(
    "DATABASE_URL",
    "sqlite:///database/labvisionai.db"
)


# ========================================================
# OCR
# ========================================================

TESSERACT_CMD = Environment.get(
    "TESSERACT_CMD",
    ""
)

OCR_LANGUAGE = Environment.get(
    "OCR_LANGUAGE",
    "eng"
)


# ========================================================
# AI Models
# ========================================================

YOLO_MODEL = Environment.get(
    "YOLO_MODEL",
    "yolov8n.pt"
)

DEFAULT_MODEL = Environment.get(
    "DEFAULT_MODEL",
    "latest"
)


# ========================================================
# Logging
# ========================================================

LOG_LEVEL = Environment.get(
    "LOG_LEVEL",
    "INFO"
)


# ========================================================
# Upload Limits
# ========================================================

MAX_UPLOAD_SIZE_MB = Environment.get_int(
    "MAX_UPLOAD_SIZE_MB",
    100
)


# ========================================================
# Session
# ========================================================

SESSION_TIMEOUT = Environment.get_int(
    "SESSION_TIMEOUT",
    60
)


# ========================================================
# Future Cloud Integrations (Optional)
# ========================================================

OPENAI_API_KEY = Environment.get("OPENAI_API_KEY")
AZURE_OPENAI_API_KEY = Environment.get("AZURE_OPENAI_API_KEY")
GOOGLE_API_KEY = Environment.get("GOOGLE_API_KEY")