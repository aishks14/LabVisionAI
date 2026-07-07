"""
=========================================================
LabVisionAI
Authentication Manager

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Handles user authentication.
=========================================================
"""

from src.auth.password_manager import password_manager
from src.auth.session import session
from src.database.repositories import (
    audit_repository,
    user_repository,
)
from src.utils.constants import (
    ACTION_LOGIN,
    ACTION_LOGOUT,
    ENTITY_USER,
)


class AuthenticationManager:
    """Application authentication manager."""

    @staticmethod
    def login(
        username: str,
        password: str,
    ) -> bool:
        user = user_repository.get_by_username(username)

        if user is None:
            return False

        if not user["is_active"]:
            return False

        if not password_manager.verify_password(
            password,
            user["password_hash"],
        ):
            return False

        session.login(
            user_id=user["id"],
            username=user["username"],
            role=user["role_name"],
        )

        user_repository.update_last_login(user["id"])

        audit_repository.log(
            user_id=user["id"],
            action=ACTION_LOGIN,
            entity=ENTITY_USER,
            entity_id=user["id"],
            details=f"User '{username}' logged in.",
        )

        return True

    @staticmethod
    def logout() -> None:
        user_id = session.user_id()

        username = session.username()

        if user_id is not None:
            audit_repository.log(
                user_id=user_id,
                action=ACTION_LOGOUT,
                entity=ENTITY_USER,
                entity_id=user_id,
                details=f"User '{username}' logged out.",
            )

        session.logout()

    @staticmethod
    def current_user():
        return {
            "user_id": session.user_id(),
            "username": session.username(),
            "role": session.role(),
        }

    @staticmethod
    def is_authenticated() -> bool:
        return session.is_authenticated()

    @staticmethod
    def require_login() -> bool:
        return session.is_authenticated()


authentication = AuthenticationManager()