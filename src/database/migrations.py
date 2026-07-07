"""
=========================================================
LabVisionAI
Database Migrations

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Creates and updates the SQLite database schema.
=========================================================
"""

from __future__ import annotations

from src.database.database import database
from src.database.models import get_tables


class MigrationManager:
    """Database migration manager."""

    def create_tables(self) -> None:
        """
        Create all database tables.
        """

        tables = get_tables()

        for table_name, sql in tables.items():

            try:

                database.executescript(sql)

                print(f"[OK] Created table: {table_name}")

            except Exception as ex:

                print(
                    f"[ERROR] Failed creating "
                    f"{table_name}: {ex}"
                )

                raise

    def initialize(self) -> None:
        """
        Initialize the database.
        """

        self.create_tables()

    def migrate(self) -> None:
        """
        Apply pending database migrations.

        Placeholder for future schema upgrades.
        """

        print(
            "No pending database migrations."
        )

    def reset(self) -> None:
        """
        Reset database.

        WARNING:
        Drops all tables.
        """

        tables = get_tables()

        for table_name in reversed(tables.keys()):

            database.execute(
                f"DROP TABLE IF EXISTS {table_name}"
            )

        self.create_tables()

    def verify(self) -> bool:
        """
        Verify that all required tables exist.
        """

        tables = get_tables()

        for table_name in tables.keys():

            if not database.table_exists(
                table_name
            ):

                return False

        return True


migration_manager = MigrationManager()


def initialize_database() -> None:
    """
    Initialize the application database.

    Call once during application startup.
    """

    migration_manager.initialize()