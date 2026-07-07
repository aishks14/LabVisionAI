"""
=========================================================
LabVisionAI
User Repository

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Handles all database operations related to users.
=========================================================
"""

from typing import List, Optional
from src.database.database import db
from src.database.repositories.base_repository import BaseRepository


class UserRepository(BaseRepository):
    """Repository for user CRUD operations."""

    table_name = "users"

    def create_user(
        self,
        username: str,
        full_name: str,
        email: str,
        password_hash: str,
        role_id: int,
    ) -> int:
        query = """
        INSERT INTO users (
            username,
            full_name,
            email,
            password_hash,
            role_id
        )
        VALUES (?, ?, ?, ?, ?)
        """

        db.execute(
            query,
            (
                username,
                full_name,
                email,
                password_hash,
                role_id,
            ),
        )

        db.commit()
        return db.last_insert_id

    def update_user(
        self,
        user_id: int,
        full_name: str,
        email: str,
        role_id: int,
        is_active: bool,
    ) -> bool:
        query = """
        UPDATE users
        SET
            full_name = ?,
            email = ?,
            role_id = ?,
            is_active = ?
        WHERE id = ?
        """

        cursor = db.execute(
            query,
            (
                full_name,
                email,
                role_id,
                int(is_active),
                user_id,
            ),
        )

        db.commit()
        return cursor.rowcount > 0

    def get_by_username(self, username: str) -> Optional[dict]:
        query = """
        SELECT *
        FROM users
        WHERE username = ?
        """

        return db.fetch_one(query, (username,))

    def get_by_email(self, email: str) -> Optional[dict]:
        query = """
        SELECT *
        FROM users
        WHERE email = ?
        """

        return db.fetch_one(query, (email,))

    def get_active_users(self) -> List[dict]:
        query = """
        SELECT *
        FROM users
        WHERE is_active = 1
        ORDER BY full_name
        """

        return db.fetch_all(query)

    def update_last_login(self, user_id: int) -> None:
        query = """
        UPDATE users
        SET last_login = CURRENT_TIMESTAMP
        WHERE id = ?
        """

        db.execute(query, (user_id,))
        db.commit()

    def change_password(
        self,
        user_id: int,
        password_hash: str,
    ) -> bool:
        query = """
        UPDATE users
        SET password_hash = ?
        WHERE id = ?
        """

        cursor = db.execute(
            query,
            (
                password_hash,
                user_id,
            ),
        )

        db.commit()
        return cursor.rowcount > 0

    def deactivate_user(self, user_id: int) -> bool:
        query = """
        UPDATE users
        SET is_active = 0
        WHERE id = ?
        """

        cursor = db.execute(query, (user_id,))
        db.commit()
        return cursor.rowcount > 0

    def activate_user(self, user_id: int) -> bool:
        query = """
        UPDATE users
        SET is_active = 1
        WHERE id = ?
        """

        cursor = db.execute(query, (user_id,))
        db.commit()
        return cursor.rowcount > 0

user_repository = UserRepository()