"""
=========================================================
LabVisionAI
Helper Functions

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Common helper functions used across the application.
=========================================================
"""

from __future__ import annotations

import uuid
from datetime import datetime
from pathlib import Path
from typing import Any, Iterable


def generate_uuid() -> str:
    """Generate a unique UUID string."""
    return str(uuid.uuid4())


def timestamp() -> str:
    """Return the current timestamp."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def current_date() -> str:
    """Return the current date."""
    return datetime.now().strftime("%Y-%m-%d")


def current_time() -> str:
    """Return the current time."""
    return datetime.now().strftime("%H:%M:%S")


def ensure_directory(path: str | Path) -> Path:
    """
    Create a directory if it does not exist.
    """

    directory = Path(path)

    directory.mkdir(
        parents=True,
        exist_ok=True,
    )

    return directory


def file_exists(path: str | Path) -> bool:
    """Check whether a file exists."""
    return Path(path).exists()


def get_file_extension(path: str | Path) -> str:
    """Return file extension in lowercase."""
    return Path(path).suffix.lower()


def remove_file(path: str | Path) -> bool:
    """
    Delete a file if it exists.
    """

    file_path = Path(path)

    if file_path.exists():
        file_path.unlink()
        return True

    return False


def format_bytes(size: int) -> str:
    """
    Convert bytes into a human-readable string.
    """

    units = [
        "B",
        "KB",
        "MB",
        "GB",
        "TB",
    ]

    value = float(size)

    for unit in units:
        if value < 1024:
            return f"{value:.2f} {unit}"

        value /= 1024

    return f"{value:.2f} PB"


def format_duration(seconds: float) -> str:
    """
    Convert seconds into HH:MM:SS.
    """

    hours = int(seconds // 3600)

    minutes = int((seconds % 3600) // 60)

    secs = int(seconds % 60)

    return f"{hours:02}:{minutes:02}:{secs:02}"


def safe_float(
    value: Any,
    default: float = 0.0,
) -> float:
    """
    Convert value to float safely.
    """

    try:
        return float(value)
    except (TypeError, ValueError):
        return default


def safe_int(
    value: Any,
    default: int = 0,
) -> int:
    """
    Convert value to integer safely.
    """

    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def chunks(
    items: Iterable[Any],
    size: int,
):
    """
    Yield successive chunks from an iterable.
    """

    items = list(items)

    for index in range(0, len(items), size):
        yield items[index:index + size]


def is_empty(value: Any) -> bool:
    """
    Check whether a value is considered empty.
    """

    return value in (
        None,
        "",
        [],
        {},
        (),
    )


def truncate(
    text: str,
    length: int = 50,
) -> str:
    """
    Truncate long text.
    """

    if len(text) <= length:
        return text

    return text[:length] + "..."


def capitalize_words(text: str) -> str:
    """
    Capitalize each word.
    """

    return text.title()