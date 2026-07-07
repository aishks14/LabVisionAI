"""
=========================================================
LabVisionAI
System Service

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Business logic for application settings and
system information.
=========================================================
"""

from __future__ import annotations

import platform
import sqlite3
from pathlib import Path
from typing import Any

from config import (
    APP_NAME,
    APP_VERSION,
    DATABASE_PATH,
    ENVIRONMENT,
)
from src.database.repositories.settings_repository import (
    settings_repository,
)
from src.database.repositories.system_repository import (
    system_repository,
)


class SystemService:
    """System management service."""

    def save_settings(
        self,
        settings: dict[str, Any],
    ) -> bool:
        """
        Save application settings.
        """

        return settings_repository.save(
            settings
        )

    def load_settings(
        self,
    ) -> dict[str, Any]:
        """
        Load application settings.
        """

        return settings_repository.load()

    def reset_settings(
        self,
    ) -> bool:
        """
        Reset settings to default values.
        """

        return settings_repository.reset()

    def get_system_information(
        self,
    ) -> dict[str, Any]:
        """
        Return system information.
        """

        return {
            "Application": APP_NAME,
            "Version": APP_VERSION,
            "Environment": ENVIRONMENT,
            "Operating System": platform.system(),
            "OS Version": platform.release(),
            "Python Version": platform.python_version(),
            "Database": "SQLite",
            "Database Path": str(DATABASE_PATH),
            "Database Status": (
                "Connected"
                if self.database_connected()
                else "Disconnected"
            ),
        }

    def get_health_status(
        self,
    ) -> dict[str, str]:
        """
        Return application health.
        """

        return {
            "Database": (
                "Healthy"
                if self.database_connected()
                else "Unavailable"
            ),
            "Application": "Running",
        }

    def database_connected(
        self,
    ) -> bool:
        """
        Check database connectivity.
        """

        try:

            connection = sqlite3.connect(
                DATABASE_PATH
            )

            connection.close()

            return True

        except Exception:

            return False

    def database_exists(
        self,
    ) -> bool:
        """
        Check database file exists.
        """

        return Path(
            DATABASE_PATH
        ).exists()

    def get_logs(
        self,
        limit: int = 100,
    ) -> list[dict]:
        """
        Return recent application logs.
        """

        return system_repository.get_logs(
            limit
        )

    def clear_logs(
        self,
    ) -> bool:
        """
        Clear application logs.
        """

        return system_repository.clear_logs()

    def backup_database(
        self,
    ) -> bool:
        """
        Create database backup.
        """

        return system_repository.backup_database()


system_service = SystemService()