"""
=========================================================
LabVisionAI
Database Manager

Author  : Aishwarya Kumar Singh
Version : 2.0.0

SQLite Database Manager
=========================================================
"""

from __future__ import annotations

import sqlite3
from contextlib import contextmanager
from pathlib import Path

from config import DATABASE_PATH


class Database:
    """SQLite database manager."""

    def __init__(
        self,
        database_path: str | Path = DATABASE_PATH,
    ):

        self.database_path = Path(database_path)

        self.database_path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        self.connection = sqlite3.connect(
            self.database_path,
            check_same_thread=False,
        )

        self.connection.row_factory = sqlite3.Row

    # =====================================================
    # Session
    # =====================================================

    @contextmanager
    def session(self):

        try:
            yield self.connection
            self.connection.commit()

        except Exception:
            self.connection.rollback()
            raise

    # =====================================================
    # Execute
    # =====================================================

    def execute(
        self,
        query: str,
        parameters: tuple = (),
    ):

        with self.session() as conn:
            cursor = conn.execute(
                query,
                parameters,
            )
            return cursor

    # =====================================================
    # Execute Script
    # =====================================================

    def executescript(
        self,
        script: str,
    ):

        with self.session() as conn:
            conn.executescript(script)

    # =====================================================
    # Fetch One
    # =====================================================

    def fetch_one(
        self,
        query: str,
        parameters: tuple = (),
    ):

        cursor = self.execute(
            query,
            parameters,
        )

        row = cursor.fetchone()

        if row is None:
            return None
        return dict(row)

    # =====================================================
    # Fetch All
    # =====================================================

    def fetch_all(
        self,
        query: str,
        parameters: tuple = (),
    ):

        cursor = self.execute(
            query,
            parameters,
        )

        return [
            dict(row)
            for row in cursor.fetchall()
        ]

    # =====================================================
    # Last Insert Id
    # =====================================================

    @property
    def last_insert_id(self):

        row = self.fetch_one(
            "SELECT last_insert_rowid() AS id"
        )

        return row["id"]

    # =====================================================
    # Commit
    # =====================================================

    def commit(self):
        self.connection.commit()

    # =====================================================
    # Rollback
    # =====================================================

    def rollback(self):
        self.connection.rollback()

    # =====================================================
    # Table Exists
    # =====================================================

    def table_exists(
        self,
        table_name: str,
    ) -> bool:

        row = self.fetch_one(
            """
            SELECT name
            FROM sqlite_master
            WHERE type='table'
            AND name=?
            """,
            (
                table_name,
            ),
        )

        return row is not None

    # =====================================================
    # Create Tables
    # =====================================================

    def initialize(self):

        from src.database.models import get_tables
        tables = get_tables()
        for table_name, sql in tables.items():
            self.executescript(sql)
            print(
                f"[OK] Created table: {table_name}"
            )

    # =====================================================
    # Close
    # =====================================================

    def close(self):
        if self.connection:
            self.connection.close()


database = Database()

db = database

__all__ = [
    "Database",
    "database",
    "db",
]