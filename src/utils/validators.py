"""
=========================================================
LabVisionAI
Validators

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Common validation functions.
=========================================================
"""

from __future__ import annotations

import re
from pathlib import Path

from src.utils.constants import (
    SUPPORTED_DOCUMENT_EXTENSIONS,
    SUPPORTED_IMAGE_EXTENSIONS,
)


def is_valid_email(email: str) -> bool:
    """
    Validate email address.
    """

    pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"

    return re.fullmatch(pattern, email) is not None


def is_valid_username(username: str) -> bool:
    """
    Validate username.
    """

    pattern = r"^[A-Za-z0-9_.]{3,30}$"

    return re.fullmatch(pattern, username) is not None


def is_valid_password(password: str) -> bool:
    """
    Validate password strength.

    Minimum:
        - 8 characters
        - One uppercase
        - One lowercase
        - One number
    """

    if len(password) < 8:
        return False

    if not re.search(r"[A-Z]", password):
        return False

    if not re.search(r"[a-z]", password):
        return False

    if not re.search(r"\d", password):
        return False

    return True


def is_valid_version(version: str) -> bool:
    """
    Validate semantic version.

    Example:
        1.0.0
        2.3.5
    """

    pattern = r"^\d+\.\d+\.\d+$"

    return re.fullmatch(pattern, version) is not None


def is_valid_image(file_path: str | Path) -> bool:
    """
    Check supported image extension.
    """

    extension = Path(file_path).suffix.lower()

    return extension in SUPPORTED_IMAGE_EXTENSIONS


def is_valid_document(file_path: str | Path) -> bool:
    """
    Check supported document extension.
    """

    extension = Path(file_path).suffix.lower()

    return extension in SUPPORTED_DOCUMENT_EXTENSIONS


def validate_confidence(value: float) -> bool:
    """
    Validate confidence score.
    """

    return 0.0 <= value <= 1.0


def validate_percentage(value: float) -> bool:
    """
    Validate percentage.
    """

    return 0.0 <= value <= 100.0


def validate_positive_integer(value: int) -> bool:
    """
    Validate positive integer.
    """

    return value > 0


def validate_positive_number(value: float) -> bool:
    """
    Validate positive number.
    """

    return value > 0


def validate_learning_rate(value: float) -> bool:
    """
    Validate learning rate.
    """

    return 0.000001 <= value <= 1.0


def validate_image_size(size: int) -> bool:
    """
    Validate image size.

    Must be a positive multiple of 32.
    """

    if size <= 0:
        return False

    return size % 32 == 0


def validate_split_ratio(
    train: float,
    validation: float,
    test: float,
) -> bool:
    """
    Validate dataset split.
    """

    total = train + validation + test

    return abs(total - 1.0) < 0.0001


def validate_bbox(
    x_min: float,
    y_min: float,
    x_max: float,
    y_max: float,
) -> bool:
    """
    Validate bounding box.
    """

    if x_min >= x_max:
        return False

    if y_min >= y_max:
        return False

    return True


def validate_required(value) -> bool:
    """
    Check if value is provided.
    """

    return value not in (
        None,
        "",
    )


def validate_file_exists(path: str | Path) -> bool:
    """
    Check whether a file exists.
    """

    return Path(path).exists()