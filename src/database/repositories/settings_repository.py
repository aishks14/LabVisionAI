"""
=========================================================
LabVisionAI
Settings Repository

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Database operations for application settings.
=========================================================
"""

from __future__ import annotations

from typing import Any

from src.database.database import database
from src.database.repositories.base_repository import BaseRepository


class SettingsRepository(BaseRepository):
    """Repository for application settings."""

    table_name = "settings"

    def load(self) -> dict[str, Any]:
        """
        Load all application settings.
        """

        query = """
        SELECT setting_key,
               setting_value
        FROM settings
        """

        rows = database.fetch_all(query)

        return {
            row["setting_key"]: row["setting_value"]
            for row in rows
        }

    def save(
        self,
        settings: dict[str, Any],
    ) -> bool:
        """
        Save application settings.
        """

        query = """
        INSERT INTO settings
        (
            setting_key,
            setting_value
        )
        VALUES (?, ?)
        ON CONFLICT(setting_key)
        DO UPDATE SET
            setting_value = excluded.setting_value,
            updated_at = CURRENT_TIMESTAMP
        """

        for key, value in settings.items():

            database.execute(
                query,
                (
                    key,
                    str(value),
                ),
            )

        return True

    def get(
        self,
        key: str,
        default: Any = None,
    ) -> Any:
        """
        Return a single setting.
        """

        query = """
        SELECT setting_value
        FROM settings
        WHERE setting_key = ?
        """

        result = database.fetch_one(
            query,
            (key,),
        )

        if result is None:
            return default

        return result["setting_value"]

    def set(
        self,
        key: str,
        value: Any,
    ) -> bool:
        """
        Save a single setting.
        """

        return self.save(
            {
                key: value,
            }
        )

    def delete(
        self,
        key: str,
    ) -> bool:
        """
        Delete a setting.
        """

        query = """
        DELETE
        FROM settings
        WHERE setting_key = ?
        """

        database.execute(
            query,
            (key,),
        )

        return True

    def reset(self) -> bool:
        """
        Reset all application settings.
        """

        query = """
        DELETE FROM settings
        """

        database.execute(query)

        return True

    def exists(
        self,
        key: str,
    ) -> bool:
        """
        Check whether a setting exists.
        """

        query = """
        SELECT 1
        FROM settings
        WHERE setting_key = ?
        LIMIT 1
        """

        result = database.fetch_one(
            query,
            (key,),
        )

        return result is not None

    def get_statistics(self) -> dict[str, int]:
        """
        Return repository statistics.
        """

        query = """
        SELECT COUNT(*) AS total
        FROM settings
        """

        result = database.fetch_one(query)

        return {
            "total_settings": (
                result["total"]
                if result
                else 0
            )
        }


settings_repository = SettingsRepository()