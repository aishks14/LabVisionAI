"""
=========================================================
LabVisionAI
Application Constants

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Centralized application constants.

Avoid hardcoded values throughout the application.
=========================================================
"""

# ======================================================
# Application
# ======================================================

APP_NAME = "LabVisionAI"
APP_VERSION = "1.0.0"

# ======================================================
# User Roles
# ======================================================

ROLE_ADMIN = "Administrator"
ROLE_LAB_MANAGER = "Lab Manager"
ROLE_TECHNICIAN = "Technician"
ROLE_VIEWER = "Viewer"

ROLES = (
    ROLE_ADMIN,
    ROLE_LAB_MANAGER,
    ROLE_TECHNICIAN,
    ROLE_VIEWER,
)

# ======================================================
# Dataset Splits
# ======================================================

TRAIN_SPLIT = "train"
VALIDATION_SPLIT = "validation"
TEST_SPLIT = "test"
UNASSIGNED_SPLIT = "unassigned"

DATASET_SPLITS = (
    TRAIN_SPLIT,
    VALIDATION_SPLIT,
    TEST_SPLIT,
    UNASSIGNED_SPLIT,
)

# ======================================================
# Dataset Status
# ======================================================

DATASET_PENDING = "Pending"
DATASET_READY = "Ready"
DATASET_PROCESSING = "Processing"

# ======================================================
# Annotation Status
# ======================================================

ANNOTATION_PENDING = "Pending"
ANNOTATION_COMPLETED = "Completed"

# ======================================================
# Training Status
# ======================================================

TRAINING_PENDING = "Pending"
TRAINING_RUNNING = "Running"
TRAINING_COMPLETED = "Completed"
TRAINING_FAILED = "Failed"
TRAINING_STOPPED = "Stopped"

# ======================================================
# Model Status
# ======================================================

MODEL_TRAINING = "Training"
MODEL_READY = "Ready"
MODEL_ACTIVE = "Active"
MODEL_INACTIVE = "Inactive"
MODEL_ARCHIVED = "Archived"
MODEL_FAILED = "Failed"

# ======================================================
# Deployment Status
# ======================================================

DEPLOYMENT_ACTIVE = "Active"
DEPLOYMENT_INACTIVE = "Inactive"

# ======================================================
# OCR Status
# ======================================================

OCR_PENDING = "Pending"
OCR_PROCESSING = "Processing"
OCR_COMPLETED = "Completed"
OCR_FAILED = "Failed"

# ======================================================
# Audit Actions
# ======================================================

ACTION_CREATE = "CREATE"
ACTION_UPDATE = "UPDATE"
ACTION_DELETE = "DELETE"
ACTION_LOGIN = "LOGIN"
ACTION_LOGOUT = "LOGOUT"
ACTION_DEPLOY = "DEPLOY"
ACTION_ROLLBACK = "ROLLBACK"
ACTION_UNDEPLOY = "UNDEPLOY"
ACTION_REGISTER = "REGISTER"
ACTION_STATUS_CHANGE = "STATUS_CHANGE"
ACTION_PASSWORD_CHANGED = "PASSWORD_CHANGED"
ACTION_TRAINING_STARTED = "TRAINING_STARTED"
ACTION_TRAINING_COMPLETED = "TRAINING_COMPLETED"
ACTION_TRAINING_FAILED = "TRAINING_FAILED"

# ======================================================
# Entity Names
# ======================================================

ENTITY_USER = "User"
ENTITY_DATASET = "Dataset"
ENTITY_MODEL = "Model"
ENTITY_DEPLOYMENT = "Deployment"
ENTITY_ANNOTATION = "Annotation"
ENTITY_REPORT = "OCR Report"
ENTITY_SYSTEM = "System Settings"

# ======================================================
# Supported Image Formats
# ======================================================

SUPPORTED_IMAGE_EXTENSIONS = (
    ".jpg",
    ".jpeg",
    ".png",
    ".bmp",
    ".tif",
    ".tiff",
)

# ======================================================
# Supported Document Formats
# ======================================================

SUPPORTED_DOCUMENT_EXTENSIONS = (
    ".pdf",
)

# ======================================================
# Export Formats
# ======================================================

EXPORT_CSV = "CSV"
EXPORT_EXCEL = "Excel"
EXPORT_JSON = "JSON"
EXPORT_PDF = "PDF"

EXPORT_FORMATS = (
    EXPORT_CSV,
    EXPORT_EXCEL,
    EXPORT_JSON,
    EXPORT_PDF,
)

# ======================================================
# Default Model
# ======================================================

DEFAULT_MODEL_VERSION = "1.0.0"

DEFAULT_MODEL_NAME = "LabVisionAI"

# ======================================================
# Default Theme
# ======================================================

THEME_LIGHT = "light"
THEME_DARK = "dark"

# ======================================================
# Confidence
# ======================================================

DEFAULT_CONFIDENCE = 0.50

# ======================================================
# Pagination
# ======================================================

DEFAULT_PAGE_SIZE = 25

MAX_PAGE_SIZE = 100

# ======================================================
# Table Names
# ======================================================

TABLE_USERS = "users"
TABLE_ROLES = "roles"
TABLE_DATASETS = "datasets"
TABLE_DATASET_IMAGES = "dataset_images"
TABLE_ANNOTATIONS = "annotations"
TABLE_TRAINING_JOBS = "training_jobs"
TABLE_TRAINED_MODELS = "trained_models"
TABLE_DEPLOYMENTS = "deployments"
TABLE_OCR_REPORTS = "ocr_reports"
TABLE_AUDIT_LOGS = "audit_logs"
TABLE_APP_SETTINGS = "app_settings"

# ======================================================
# File Types
# ======================================================

IMAGE = "Image"
PDF = "PDF"

# ======================================================
# Messages
# ======================================================

SUCCESS = "Success"
FAILED = "Failed"
WARNING = "Warning"
ERROR = "Error"
INFO = "Information"