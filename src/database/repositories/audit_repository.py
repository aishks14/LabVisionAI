"""
=========================================================
LabVisionAI
Audit Repository

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Handles application audit logging.
=========================================================
"""

from typing import List, Optional

from src.database.database import db
from src.database.repositories.base_repository import BaseRepository


class AuditRepository(BaseRepository):
    """Repository for audit log operations."""

    table_name = "audit_logs"

    def log(
        self,
        user_id: Optional[int],
        action: str,
        entity: str,
        entity_id: Optional[int] = None,
        details: str = "",
    ) -> int:
        query = """
        INSERT INTO audit_logs (
            user_id,
            action,
            entity,
            entity_id,
            details
        )
        VALUES (?, ?, ?, ?, ?)
        """

        db.execute(
            query,
            (
                user_id,
                action,
                entity,
                entity_id,
                details,
            ),
        )

        db.commit()
        return db.last_insert_id

    def get_recent_logs(self, limit: int = 100) -> List:
        query = """
        SELECT
            a.*,
            u.username
        FROM audit_logs a
        LEFT JOIN users u
            ON a.user_id = u.id
        ORDER BY a.created_at DESC
        LIMIT ?
        """

        return db.fetch_all(query, (limit,))

    def get_logs_by_user(self, user_id: int) -> List:
        query = """
        SELECT *
        FROM audit_logs
        WHERE user_id = ?
        ORDER BY created_at DESC
        """

        return db.fetch_all(query, (user_id,))

    def get_logs_by_entity(
        self,
        entity: str,
        entity_id: Optional[int] = None,
    ) -> List:
        if entity_id is None:
            query = """
            SELECT *
            FROM audit_logs
            WHERE entity = ?
            ORDER BY created_at DESC
            """

            return db.fetch_all(query, (entity,))

        query = """
        SELECT *
        FROM audit_logs
        WHERE entity = ?
        AND entity_id = ?
        ORDER BY created_at DESC
        """

        return db.fetch_all(
            query,
            (
                entity,
                entity_id,
            ),
        )

    def search_logs(self, keyword: str) -> List:
        query = """
        SELECT
            a.*,
            u.username
        FROM audit_logs a
        LEFT JOIN users u
            ON a.user_id = u.id
        WHERE
            a.action LIKE ?
            OR a.entity LIKE ?
            OR a.details LIKE ?
            OR u.username LIKE ?
        ORDER BY a.created_at DESC
        """

        keyword = f"%{keyword}%"

        return db.fetch_all(
            query,
            (
                keyword,
                keyword,
                keyword,
                keyword,
            ),
        )

    def delete_old_logs(self, days: int) -> int:
        query = """
        DELETE FROM audit_logs
        WHERE created_at < datetime('now', '-' || ? || ' days')
        """

        cursor = db.execute(query, (days,))
        db.commit()

        return cursor.rowcount

    def clear_logs(self) -> None:
        db.execute("DELETE FROM audit_logs")
        db.commit()


audit_repository = AuditRepository()