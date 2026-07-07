"""
=========================================================
LabVisionAI
Deployment Repository

Author  : Aishwarya Kumar Singh
Version : 2.0.0

Handles model deployment operations.
=========================================================
"""

from __future__ import annotations

from typing import Optional

from src.database.database import db
from src.database.repositories.base_repository import (
    BaseRepository,
)


class DeploymentRepository(
    BaseRepository
):
    """Repository for deployment operations."""

    table_name = "deployments"

    # =====================================================
    # Active Deployment
    # =====================================================

    def get_active(
        self,
    ) -> Optional[dict]:
        """
        Return active deployment.
        """

        query = """
        SELECT *
        FROM deployments
        WHERE status='Active'
        ORDER BY id DESC
        LIMIT 1
        """

        return db.fetch_one(query)

    # Backward compatibility

    def get_active_deployment(
        self,
    ):

        return self.get_active()

    # =====================================================
    # Deploy
    # =====================================================

    def deploy(
        self,
        model_name: str,
        model_path: str,
        version: str,
        confidence: float,
        iou: float,
    ) -> bool:
        """
        Deploy a trained model.
        """

        self.stop_all()

        db.execute(
            """
            INSERT INTO deployments
            (
                model_name,
                model_path,
                version,
                confidence,
                iou,
                status
            )
            VALUES
            (
                ?,
                ?,
                ?,
                ?,
                ?,
                'Active'
            )
            """,
            (
                model_name,
                model_path,
                version,
                confidence,
                iou,
            ),
        )

        db.execute(
            """
            UPDATE models
            SET
                is_active = 0,
                status = 'Archived'
            """
        )

        db.execute(
            """
            UPDATE models
            SET
                is_active = 1,
                status = 'Active'
            WHERE
                name = ?
                AND version = ?
            """,
            (
                model_name,
                version,
            ),
        )

        return True

    # =====================================================
    # Stop Deployment
    # =====================================================

    def stop_all(
        self,
    ) -> bool:
        """
        Stop every active deployment.
        """

        db.execute(
            """
            UPDATE deployments
            SET status='Inactive'
            WHERE status='Active'
            """
        )

        db.execute(
            """
            UPDATE models
            SET
                is_active = 0,
                status = 'Archived'
            WHERE is_active = 1
            """
        )

        return True

    # =====================================================
    # Configuration
    # =====================================================

    def update_configuration(
        self,
        confidence: float,
        iou: float,
    ) -> bool:
        """
        Update active deployment.
        """

        db.execute(
            """
            UPDATE deployments
            SET
                confidence=?,
                iou=?
            WHERE status='Active'
            """,
            (
                confidence,
                iou,
            ),
        )

        return True
    
    def get_configuration(
        self,
    ) -> dict:
        """
        Return deployment configuration.
        """

        deployment = self.get_active()

        if deployment is None:

            return {
                "confidence": 0.50,
                "iou": 0.45,
            }

        return {
            "confidence": deployment.get(
                "confidence",
                0.50,
            ),
            "iou": deployment.get(
                "iou",
                0.45,
            ),
        }

    # =====================================================
    # History
    # =====================================================

    def get_history(
        self,
    ) -> list[dict]:
        """
        Return deployment history.
        """

        return db.fetch_all(
            """
            SELECT *
            FROM deployments
            ORDER BY id DESC
            """
        )

    # Backward compatibility

    def get_deployment_history(
        self,
    ):

        return self.get_history()

    def history(
        self,
    ):

        return self.get_history()

    # =====================================================
    # Statistics
    # =====================================================

    def get_statistics(
        self,
    ) -> dict:
        """
        Return deployment statistics.
        """

        total = db.fetch_one(
            """
            SELECT COUNT(*) AS total
            FROM deployments
            """
        )

        active = db.fetch_one(
            """
            SELECT COUNT(*) AS total
            FROM deployments
            WHERE status='Active'
            """
        )

        inactive = db.fetch_one(
            """
            SELECT COUNT(*) AS total
            FROM deployments
            WHERE status='Inactive'
            """
        )

        return {
            "total": (
                total["total"]
                if total
                else 0
            ),
            "active": (
                active["total"]
                if active
                else 0
            ),
            "inactive": (
                inactive["total"]
                if inactive
                else 0
            ),
        }

    # =====================================================
    # Rollback
    # =====================================================

    def rollback(
        self,
        deployment_id: int,
    ) -> bool:
        """
        Rollback deployment.
        """

        deployment = db.fetch_one(
            """
            SELECT *
            FROM deployments
            WHERE id = ?
            """,
            (
                deployment_id,
            ),
        )

        if deployment is None:

            return False

        self.stop_all()

        db.execute(
            """
            UPDATE deployments
            SET status='Active'
            WHERE id=?
            """,
            (
                deployment_id,
            ),
        )

        db.execute(
            """
            UPDATE models
            SET
                is_active=1,
                status='Active'
            WHERE
                name=?
                AND version=?
            """,
            (
                deployment["model_name"],
                deployment["version"],
            ),
        )

        return True
    
    # =====================================================
    # Undeploy
    # =====================================================

    def undeploy(
        self,
    ) -> bool:
        """
        Remove the active deployment.
        """

        return self.stop_all()

    # =====================================================
    # Delete Deployment
    # =====================================================

    def delete(
        self,
        deployment_id: int,
    ) -> bool:
        """
        Delete a deployment record.
        """

        db.execute(
            """
            DELETE
            FROM deployments
            WHERE id = ?
            """,
            (
                deployment_id,
            ),
        )

        return True

    # =====================================================
    # Utilities
    # =====================================================

    def exists(
        self,
        deployment_id: int,
    ) -> bool:
        """
        Check whether a deployment exists.
        """

        deployment = db.fetch_one(
            """
            SELECT id
            FROM deployments
            WHERE id = ?
            """,
            (
                deployment_id,
            ),
        )

        return deployment is not None

    def count(
        self,
    ) -> int:
        """
        Return total deployment count.
        """

        result = db.fetch_one(
            """
            SELECT COUNT(*) AS total
            FROM deployments
            """
        )

        if result is None:

            return 0

        return result.get(
            "total",
            0,
        )


deployment_repository = DeploymentRepository()

__all__ = [
    "DeploymentRepository",
    "deployment_repository",
]