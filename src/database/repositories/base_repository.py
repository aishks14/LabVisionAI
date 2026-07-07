"""
=========================================================
LabVisionAI
Base Repository

Author  : Aishwarya Kumar Singh
Version : 2.0.0

Base CRUD Repository
=========================================================
"""

from __future__ import annotations

from src.database.database import db


class BaseRepository:

    table_name = None

    # =====================================================
    # Get By ID
    # =====================================================

    def get_by_id(
        self,
        record_id: int,
    ):

        return db.fetch_one(
            f"""
            SELECT *
            FROM {self.table_name}
            WHERE id=?
            """,
            (
                record_id,
            ),
        )

    # =====================================================
    # Get All
    # =====================================================

    def get_all(self):

        return db.fetch_all(
            f"""
            SELECT *
            FROM {self.table_name}
            ORDER BY id DESC
            """
        )

    # =====================================================
    # Delete
    # =====================================================

    def delete(
        self,
        record_id: int,
    ):

        db.execute(
            f"""
            DELETE
            FROM {self.table_name}
            WHERE id=?
            """,
            (
                record_id,
            ),
        )

        return True

    # =====================================================
    # Count
    # =====================================================

    def count(self):

        row = db.fetch_one(
            f"""
            SELECT COUNT(*) total
            FROM {self.table_name}
            """
        )

        return row["total"]

    # =====================================================
    # Exists
    # =====================================================

    def exists(
        self,
        record_id: int,
    ):

        row = db.fetch_one(
            f"""
            SELECT id
            FROM {self.table_name}
            WHERE id=?
            """,
            (
                record_id,
            ),
        )

        return row is not None