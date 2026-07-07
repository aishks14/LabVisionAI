"""
=========================================================
LabVisionAI
Permissions

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Role Based Access Control (RBAC)
=========================================================
"""

from src.utils.constants import (
    ROLE_ADMIN,
    ROLE_LAB_MANAGER,
    ROLE_TECHNICIAN,
    ROLE_VIEWER,
)


class Permissions:
    """Application role-based permissions."""

    PERMISSIONS = {

        ROLE_ADMIN: {
            "dashboard",
            "upload",
            "datasets",
            "annotations",
            "training",
            "models",
            "deployment",
            "reports",
            "settings",
            "users",
            "audit_logs",
        },

        ROLE_LAB_MANAGER: {
            "dashboard",
            "upload",
            "datasets",
            "annotations",
            "training",
            "models",
            "deployment",
            "reports",
        },

        ROLE_TECHNICIAN: {
            "dashboard",
            "upload",
            "datasets",
            "annotations",
            "reports",
        },

        ROLE_VIEWER: {
            "dashboard",
            "reports",
        },
    }

    @classmethod
    def has_permission(
        cls,
        role: str,
        permission: str,
    ) -> bool:
        permissions = cls.PERMISSIONS.get(role, set())
        return permission in permissions

    @classmethod
    def get_permissions(
        cls,
        role: str,
    ) -> set[str]:
        return cls.PERMISSIONS.get(role, set())

    @classmethod
    def is_admin(
        cls,
        role: str,
    ) -> bool:
        return role == ROLE_ADMIN

    @classmethod
    def can_train_model(
        cls,
        role: str,
    ) -> bool:
        return cls.has_permission(role, "training")

    @classmethod
    def can_deploy_model(
        cls,
        role: str,
    ) -> bool:
        return cls.has_permission(role, "deployment")

    @classmethod
    def can_manage_users(
        cls,
        role: str,
    ) -> bool:
        return cls.has_permission(role, "users")

    @classmethod
    def can_manage_settings(
        cls,
        role: str,
    ) -> bool:
        return cls.has_permission(role, "settings")

    @classmethod
    def can_manage_datasets(
        cls,
        role: str,
    ) -> bool:
        return cls.has_permission(role, "datasets")

    @classmethod
    def can_annotate(
        cls,
        role: str,
    ) -> bool:
        return cls.has_permission(role, "annotations")

    @classmethod
    def can_process_reports(
        cls,
        role: str,
    ) -> bool:
        return cls.has_permission(role, "upload")