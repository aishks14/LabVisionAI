"""
=========================================================
LabVisionAI

Database Tests

Author  : Aishwarya Kumar Singh
Version : 1.0.0
=========================================================
"""

from pathlib import Path

from config import DATABASE_PATH
from src.database.database import database
from src.database.migrations import (
    initialize_database,
)


def test_database_file_exists():
    """
    Verify database file exists.
    """

    initialize_database()

    assert Path(
        DATABASE_PATH
    ).exists()


def test_database_connection():
    """
    Verify SQLite connection.
    """

    connection = database.connect()
    assert connection is not None
    connection.close()


def test_users_table_exists():
    """
    Verify users table.
    """

    initialize_database()
    assert database.table_exists(
        "users"
    )


def test_models_table_exists():
    """
    Verify models table.
    """

    initialize_database()

    assert database.table_exists(
        "models"
    )


def test_datasets_table_exists():
    """
    Verify datasets table.
    """

    initialize_database()

    assert database.table_exists(
        "datasets"
    )


def test_reports_table_exists():
    """
    Verify reports table.
    """

    initialize_database()

    assert database.table_exists(
        "reports"
    )


def test_annotations_table_exists():
    """
    Verify annotations table.
    """

    initialize_database()

    assert database.table_exists(
        "annotations"
    )


def test_settings_table_exists():
    """
    Verify settings table.
    """

    initialize_database()

    assert database.table_exists(
        "settings"
    )


def test_system_logs_table_exists():
    """
    Verify system logs table.
    """

    initialize_database()

    assert database.table_exists(
        "system_logs"
    )


def test_audit_logs_table_exists():
    """
    Verify audit logs table.
    """

    initialize_database()

    assert database.table_exists(
        "audit_logs"
    )


def test_database_fetch_one():
    """
    Verify fetch_one().
    """

    result = database.fetch_one(
        "SELECT 1 AS value"
    )

    assert result["value"] == 1


def test_database_fetch_all():
    """
    Verify fetch_all().
    """

    result = database.fetch_all(
        "SELECT 1 AS value"
    )

    assert len(result) == 1


def test_database_execute():
    """
    Verify execute().
    """

    database.execute(
        """
        INSERT INTO settings
        (
            setting_key,
            setting_value
        )
        VALUES (?, ?)
        """,
        (
            "pytest_key",
            "pytest_value",
        ),
    )

    result = database.fetch_one(
        """
        SELECT setting_value
        FROM settings
        WHERE setting_key=?
        """,
        (
            "pytest_key",
        ),
    )

    assert (
        result["setting_value"]
        == "pytest_value"
    )