"""
=========================================================
LabVisionAI
System Repository

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Handles application-wide system settings.
=========================================================
"""

from typing import Dict, List, Optional

from src.database.database import db
from src.database.repositories.base_repository import BaseRepository


class SystemRepository(BaseRepository):
    """Repository for application settings."""

    table_name = "app_settings"

    def get_setting(self, key: str) -> Optional[str]:
        query = """
        SELECT setting_value
        FROM app_settings
        WHERE setting_key = ?
        """

        row = db.fetch_one(query, (key,))
        return row["setting_value"] if row else None

    def set_setting(
        self,
        key: str,
        value: str,
        description: str = "",
    ) -> None:
        query = """
        INSERT INTO app_settings (
            setting_key,
            setting_value,
            description
        )
        VALUES (?, ?, ?)
        ON CONFLICT(setting_key)
        DO UPDATE SET
            setting_value = excluded.setting_value,
            description = excluded.description
        """

        db.execute(
            query,
            (
                key,
                value,
                description,
            ),
        )

        db.commit()

    def delete_setting(self, key: str) -> bool:
        query = """
        DELETE FROM app_settings
        WHERE setting_key = ?
        """

        cursor = db.execute(query, (key,))
        db.commit()

        return cursor.rowcount > 0

    def get_all_settings(self) -> Dict[str, str]:
        query = """
        SELECT
            setting_key,
            setting_value
        FROM app_settings
        ORDER BY setting_key
        """

        rows = db.fetch_all(query)

        return {
            row["setting_key"]: row["setting_value"]
            for row in rows
        }

    def get_settings_by_prefix(
        self,
        prefix: str,
    ) -> Dict[str, str]:
        query = """
        SELECT
            setting_key,
            setting_value
        FROM app_settings
        WHERE setting_key LIKE ?
        ORDER BY setting_key
        """

        rows = db.fetch_all(query, (f"{prefix}%",))

        return {
            row["setting_key"]: row["setting_value"]
            for row in rows
        }

    def setting_exists(self, key: str) -> bool:
        query = """
        SELECT 1
        FROM app_settings
        WHERE setting_key = ?
        """

        return db.fetch_one(query, (key,)) is not None

    def initialize_defaults(self) -> None:
        defaults = {
            "theme": "light",
            "language": "eng",
            "active_model": "",
            "auto_backup": "true",
            "dashboard_refresh_interval": "30",
            "default_export_format": "Excel",
            "default_confidence_threshold": "0.50"
        }

        for key, value in defaults.items():
            self.set_setting(
                key=key,
                value=value,
                description="System Default"
            )


system_repository = SystemRepository()