"""
=========================================================
LabVisionAI

Application Configuration

Author  : Aishwarya Kumar Singh
Version : 1.0.0
=========================================================
"""

from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv

# =========================================================
# Load Environment Variables
# =========================================================

load_dotenv()

# =========================================================
# Project Paths
# =========================================================

BASE_DIR = Path(__file__).resolve().parent

ASSETS_PATH = BASE_DIR / "assets"

UPLOADS_PATH = BASE_DIR / "uploads"

REPORTS_PATH = BASE_DIR / "reports"

DATASETS_PATH = BASE_DIR / "datasets"

TRAINED_MODELS_PATH = BASE_DIR / "trained_models"

ANNOTATIONS_PATH = BASE_DIR / "annotations"

DATABASE_DIRECTORY = BASE_DIR / "database"

DATABASE_PATH = DATABASE_DIRECTORY / "medocr.db"

LOGS_PATH = BASE_DIR / "logs"

EXPORTS_PATH = DATASETS_PATH / "exports"

RAW_DATASET_PATH = DATASETS_PATH / "raw"

PROCESSED_DATASET_PATH = DATASETS_PATH / "processed"

DATASET_VERSIONS_PATH = DATASETS_PATH / "versions"

# =========================================================
# Application
# =========================================================

APP_NAME = "LabVisionAI"

APP_VERSION = "1.0.0"

APP_DESCRIPTION = (
    "AI Powered Laboratory Report OCR System"
)

APP_AUTHOR = "Aishwarya Kumar Singh"

APP_EMAIL = ""

ENVIRONMENT = os.getenv(
    "ENVIRONMENT",
    "development",
)

DEBUG = os.getenv(
    "DEBUG",
    "False",
).lower() == "true"

# =========================================================
# Database
# =========================================================

DATABASE_TYPE = "SQLite"

DATABASE_TIMEOUT = 30

# =========================================================
# Authentication
# =========================================================

DEFAULT_ADMIN_USERNAME = os.getenv(
    "ADMIN_USERNAME",
    "admin",
)

DEFAULT_ADMIN_PASSWORD = os.getenv(
    "ADMIN_PASSWORD",
    "admin123",
)

SESSION_TIMEOUT = 30

# =========================================================
# OCR
# =========================================================

OCR_LANGUAGE = "en"

OCR_USE_GPU = False

OCR_USE_ANGLE_CLASSIFIER = True

# =========================================================
# Detection
# =========================================================

DEFAULT_CONFIDENCE = 0.50

DEFAULT_IOU = 0.45

DEFAULT_IMAGE_SIZE = 640

# =========================================================
# Training
# =========================================================

DEFAULT_MODEL = "yolov8n.pt"

DEFAULT_EPOCHS = 100

DEFAULT_BATCH_SIZE = 16

DEFAULT_DEVICE = "cpu"

# =========================================================
# Export
# =========================================================

SUPPORTED_EXPORTS = (
    "csv",
    "excel",
    "json",
)

# =========================================================
# Reports
# =========================================================

REPORT_FORMATS = (
    ".pdf",
    ".jpg",
    ".jpeg",
    ".png",
    ".bmp",
    ".tif",
    ".tiff",
)

# =========================================================
# Logging
# =========================================================

LOG_LEVEL = "INFO"

APP_LOG = LOGS_PATH / "app.log"

ERROR_LOG = LOGS_PATH / "error.log"

TRAINING_LOG = LOGS_PATH / "training.log"

INFERENCE_LOG = LOGS_PATH / "inference.log"

# =========================================================
# Create Required Directories
# =========================================================

DIRECTORIES = [

    ASSETS_PATH,

    UPLOADS_PATH,

    REPORTS_PATH,

    DATASETS_PATH,

    TRAINED_MODELS_PATH,

    ANNOTATIONS_PATH,

    DATABASE_DIRECTORY,

    LOGS_PATH,

    EXPORTS_PATH,

    RAW_DATASET_PATH,

    PROCESSED_DATASET_PATH,

    DATASET_VERSIONS_PATH,
]

for directory in DIRECTORIES:

    directory.mkdir(
        parents=True,
        exist_ok=True,
    )