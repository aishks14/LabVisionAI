"""
=========================================================
LabVisionAI
Model Repository

Author  : Aishwarya Kumar Singh
Version : 2.0.0

Handles trained model database operations.
=========================================================
"""

from __future__ import annotations

from pathlib import Path

from src.database.database import db
from src.database.repositories.base_repository import BaseRepository


class ModelRepository(BaseRepository):
    """Repository for trained models."""

    table_name = "models"

    # =====================================================
    # Create
    # =====================================================

    def create(
        self,
        name: str,
        version: str,
        model_path: str,
        metrics: dict | None = None,
    ) -> int:

        metrics = metrics or {}

        return db.execute(
            """
            INSERT INTO models
            (
                name,
                version,
                model_path,
                precision,
                recall,
                map,
                epochs,
                status,
                is_active
            )
            VALUES
            (
                ?,?,?,?,?,?,?,?,?
            )
            """,
            (
                name,
                version,
                model_path,
                metrics.get("precision", 0.0),
                metrics.get("recall", 0.0),
                metrics.get("map", 0.0),
                metrics.get("epochs", 0),
                "Archived",
                0,
            ),
        ).lastrowid

    # =====================================================
    # Active Model
    # =====================================================

    def get_active(self):

        return db.fetch_one(
            """
            SELECT *
            FROM models
            WHERE is_active=1
            LIMIT 1
            """
        )

    # =====================================================
    # Activate
    # =====================================================

    def activate(
        self,
        model_id: int,
    ):

        db.execute(
            """
            UPDATE models
            SET is_active=0
            """
        )

        db.execute(
            """
            UPDATE models
            SET
                is_active=1,
                status='Active'
            WHERE id=?
            """,
            (
                model_id,
            ),
        )

        return True

    # =====================================================
    # Archive
    # =====================================================

    def archive(
        self,
        model_id: int,
    ):

        db.execute(
            """
            UPDATE models
            SET
                is_active=0,
                status='Archived'
            WHERE id=?
            """,
            (
                model_id,
            ),
        )

        return True

    # =====================================================
    # Training History
    # =====================================================

    def get_training_history(self):

        return db.fetch_all(
            """
            SELECT *
            FROM models
            ORDER BY created_at DESC
            """
        )

    # =====================================================
    # Latest Model
    # =====================================================

    def latest(self):

        return db.fetch_one(
            """
            SELECT *
            FROM models
            ORDER BY id DESC
            LIMIT 1
            """
        )

    # =====================================================
    # Get By Name
    # =====================================================

    def get_by_name(
        self,
        name: str,
    ):
        """
        Return the latest model matching the given name.
        """

        return db.fetch_one(
            """
            SELECT *
            FROM models
            WHERE name=?
            ORDER BY id DESC
            LIMIT 1
            """,
            (
                name,
            ),
        )
    
    # =====================================================
    # Delete
    # =====================================================

    def delete_model(
        self,
        model_id: int,
    ):

        model = self.get_by_id(model_id)

        if model:

            path = Path(
                model["model_path"]
            )

            if path.exists():

                try:
                    path.unlink()
                except Exception:
                    pass

        db.execute(
            """
            DELETE
            FROM models
            WHERE id=?
            """,
            (
                model_id,
            ),
        )

        return True

    # =====================================================
    # Statistics
    # =====================================================

    def get_statistics(self):

        total = db.fetch_one(
            """
            SELECT COUNT(*) total
            FROM models
            """
        )["total"]

        active = db.fetch_one(
            """
            SELECT COUNT(*) total
            FROM models
            WHERE is_active=1
            """
        )["total"]

        archived = db.fetch_one(
            """
            SELECT COUNT(*) total
            FROM models
            WHERE status='Archived'
            """
        )["total"]

        return {

            "total": total,

            "active": active,

            "archived": archived,
        }


model_repository = ModelRepository()