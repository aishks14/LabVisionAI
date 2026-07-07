"""
=========================================================
LabVisionAI
Authorization Manager

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Handles Role-Based Access Control (RBAC).
=========================================================
"""

from src.auth.permissions import Permissions
from src.auth.session import session


class AuthorizationManager:
    """Application authorization manager."""

    @staticmethod
    def current_role() -> str | None:
        """
        Returns the current user's role.
        """
        return session.role()

    @staticmethod
    def has_permission(permission: str) -> bool:
        """
        Check whether the current user has
        the specified permission.
        """
        role = session.role()

        if role is None:
            return False

        return Permissions.has_permission(
            role,
            permission,
        )

    @staticmethod
    def require_permission(permission: str) -> None:
        """
        Raises PermissionError if permission
        is not available.
        """
        if not AuthorizationManager.has_permission(
            permission
        ):
            raise PermissionError(
                f"Permission denied: '{permission}'."
            )

    @staticmethod
    def is_admin() -> bool:
        role = session.role()

        if role is None:
            return False

        return Permissions.is_admin(role)

    @staticmethod
    def can_upload() -> bool:
        return AuthorizationManager.has_permission(
            "upload"
        )

    @staticmethod
    def can_manage_datasets() -> bool:
        return AuthorizationManager.has_permission(
            "datasets"
        )

    @staticmethod
    def can_annotate() -> bool:
        return AuthorizationManager.has_permission(
            "annotations"
        )

    @staticmethod
    def can_train() -> bool:
        return AuthorizationManager.has_permission(
            "training"
        )

    @staticmethod
    def can_manage_models() -> bool:
        return AuthorizationManager.has_permission(
            "models"
        )

    @staticmethod
    def can_deploy() -> bool:
        return AuthorizationManager.has_permission(
            "deployment"
        )

    @staticmethod
    def can_view_reports() -> bool:
        return AuthorizationManager.has_permission(
            "reports"
        )

    @staticmethod
    def can_manage_users() -> bool:
        return AuthorizationManager.has_permission(
            "users"
        )

    @staticmethod
    def can_manage_settings() -> bool:
        return AuthorizationManager.has_permission(
            "settings"
        )

    @staticmethod
    def can_view_audit_logs() -> bool:
        return AuthorizationManager.has_permission(
            "audit_logs"
        )


authorization = AuthorizationManager()