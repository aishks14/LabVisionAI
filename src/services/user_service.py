"""
=========================================================
LabVisionAI
User Service

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Business logic for user management.
=========================================================
"""

from __future__ import annotations

from typing import Any

from src.database.repositories.user_repository import (
    user_repository,
)


class UserService:
    """User management service."""

    def authenticate(
        self,
        username: str,
        password: str,
    ) -> dict[str, Any] | None:
        """
        Authenticate a user.
        """

        return user_repository.authenticate(
            username=username,
            password=password,
        )

    def create_user(
        self,
        username: str,
        password: str,
        full_name: str,
        email: str,
        role: str = "User",
    ) -> int:
        """
        Create a new user.
        """

        return user_repository.create(
            username=username,
            password=password,
            full_name=full_name,
            email=email,
            role=role,
        )

    def get_user(
        self,
        user_id: int,
    ) -> dict | None:
        """
        Return user by ID.
        """

        return user_repository.get_by_id(
            user_id
        )

    def get_user_by_username(
        self,
        username: str,
    ) -> dict | None:
        """
        Return user by username.
        """

        return user_repository.get_by_username(
            username
        )

    def get_all_users(
        self,
    ) -> list[dict]:
        """
        Return all users.
        """

        return user_repository.get_all()

    def update_user(
        self,
        user_id: int,
        **kwargs,
    ) -> bool:
        """
        Update user information.
        """

        return user_repository.update(
            user_id,
            **kwargs,
        )

    def change_password(
        self,
        user_id: int,
        current_password: str,
        new_password: str,
    ) -> bool:
        """
        Change user password.
        """

        return user_repository.change_password(
            user_id=user_id,
            current_password=current_password,
            new_password=new_password,
        )

    def delete_user(
        self,
        user_id: int,
    ) -> bool:
        """
        Delete a user.
        """

        return user_repository.delete(
            user_id
        )

    def get_statistics(
        self,
    ) -> dict[str, Any]:
        """
        Return user statistics.
        """

        return user_repository.get_statistics()

    def get_roles(
        self,
    ) -> list[str]:
        """
        Return available user roles.
        """

        return user_repository.get_roles()

    def user_exists(
        self,
        username: str,
    ) -> bool:
        """
        Check whether a username already exists.
        """

        return user_repository.exists(
            username
        )


user_service = UserService()