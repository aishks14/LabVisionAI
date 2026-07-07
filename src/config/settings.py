"""
=========================================================
LabVisionAI
Application Settings

Author  : Aishwarya Kumar Singh
Version : 1.0.0

This module contains all configurable settings for the
application. These settings are imported throughout the
project instead of using hard-coded values.

=========================================================
"""

from dataclasses import dataclass, field
from typing import List


# =========================================================
# Application
# =========================================================

@dataclass(frozen=True)
class AppSettings:
    NAME: str = "LabVisionAI"
    VERSION: str = "1.0.0"
    DESCRIPTION: str = "Enterprise AI-Powered Pathology OCR Platform"
    COMPANY: str = "LabVisionAI"
    PAGE_TITLE: str = "LabVisionAI"
    PAGE_ICON: str = "🩺"
    LAYOUT: str = "wide"
    INITIAL_SIDEBAR_STATE: str = "expanded"
    DEFAULT_THEME: str = "light"


# =========================================================
# OCR
# =========================================================

@dataclass(frozen=True)
class OCRSettings:

    LANGUAGE: str = "eng"
    CONFIDENCE_THRESHOLD: float = 0.50
    IMAGE_SIZE: int = 640
    DPI: int = 300
    ENABLE_PREPROCESSING: bool = True
    ENABLE_DESKEW: bool = True
    ENABLE_DENOISING: bool = True
    ENABLE_AUTO_ROTATION: bool = True


# =========================================================
# Detection
# =========================================================

@dataclass(frozen=True)
class DetectionSettings:

    MODEL_TYPE: str = "YOLOv8"
    CONFIDENCE: float = 0.50
    IOU_THRESHOLD: float = 0.45
    MAX_DETECTIONS: int = 500


# =========================================================
# Dataset
# =========================================================

@dataclass(frozen=True)
class DatasetSettings:

    TRAIN_SPLIT: float = 0.70
    VALIDATION_SPLIT: float = 0.20
    TEST_SPLIT: float = 0.10
    RANDOM_SEED: int = 42


# =========================================================
# Training
# =========================================================

@dataclass(frozen=True)
class TrainingSettings:

    DEFAULT_EPOCHS: int = 100
    DEFAULT_BATCH_SIZE: int = 16
    DEFAULT_IMAGE_SIZE: int = 640
    DEFAULT_LEARNING_RATE: float = 0.001
    DEFAULT_WORKERS: int = 4
    SAVE_BEST_ONLY: bool = True
    EARLY_STOPPING: bool = True
    PATIENCE: int = 15


# =========================================================
# Export
# =========================================================

@dataclass(frozen=True)
class ExportSettings:

    ENABLE_CSV: bool = True
    ENABLE_EXCEL: bool = True
    ENABLE_JSON: bool = True
    ENABLE_PDF: bool = True
    DEFAULT_EXPORT: str = "Excel"


# =========================================================
# Upload
# =========================================================

@dataclass(frozen=True)
class UploadSettings:

    MAX_FILE_SIZE_MB: int = 100

    ALLOWED_IMAGE_TYPES: List[str] = field(default_factory=lambda: [
        ".jpg",
        ".jpeg",
        ".png",
        ".bmp",
        ".tif",
        ".tiff"
    ])

    ALLOWED_DOCUMENT_TYPES: List[str] = field(default_factory=lambda: [
        ".pdf"
    ])


# =========================================================
# Logging
# =========================================================

@dataclass(frozen=True)
class LoggingSettings:

    LOG_LEVEL: str = "INFO"
    MAX_LOG_SIZE_MB: int = 10
    BACKUP_COUNT: int = 5


# =========================================================
# Security
# =========================================================

@dataclass(frozen=True)
class SecuritySettings:

    SESSION_TIMEOUT_MINUTES: int = 60
    PASSWORD_MIN_LENGTH: int = 8
    ENABLE_AUTHENTICATION: bool = False
    ENABLE_AUDIT_LOGS: bool = True


# =========================================================
# Dashboard
# =========================================================

@dataclass(frozen=True)
class DashboardSettings:

    REFRESH_INTERVAL_SECONDS: int = 30
    DEFAULT_CHART_HEIGHT: int = 350
    SHOW_RECENT_REPORTS: bool = True
    SHOW_ACTIVITY_LOG: bool = True
    SHOW_SYSTEM_STATUS: bool = True


# =========================================================
# Singleton Settings Objects
# =========================================================

APP_SETTINGS = AppSettings()
OCR_SETTINGS = OCRSettings()
DETECTION_SETTINGS = DetectionSettings()
DATASET_SETTINGS = DatasetSettings()
TRAINING_SETTINGS = TrainingSettings()
EXPORT_SETTINGS = ExportSettings()
UPLOAD_SETTINGS = UploadSettings()
LOGGING_SETTINGS = LoggingSettings()
SECURITY_SETTINGS = SecuritySettings()
DASHBOARD_SETTINGS = DashboardSettings()