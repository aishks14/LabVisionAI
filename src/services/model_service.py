"""
=========================================================
LabVisionAI
Model Service

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Business logic for model management.
=========================================================
"""

from __future__ import annotations

from typing import Any

from src.database.database import db
from src.database.repositories.model_repository import model_repository


class ModelService:
    """Model management service."""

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

        result = db.fetch_one(
            """
            SELECT MAX(map) AS best_map
            FROM models
            """
        )

        return {
            "total": total,
            "active": active,
            "archived": archived,
            "best_map": (
                result["best_map"]
                if result and result["best_map"] is not None
                else 0.0
            ),
        }

    def get_all_models(self) -> list[dict]:
        """
        Return all registered models.
        """

        return model_repository.get_all()

    def get_model_names(self) -> list[str]:
        """
        Return model names.
        """

        models = model_repository.get_all()

        return [
            model["name"]
            for model in models
        ]

    def get_model_by_id(
        self,
        model_id: int,
    ) -> dict | None:
        """
        Return model by ID.
        """

        return model_repository.get_by_id(
            model_id
        )

    def get_model_details(
        self,
        model_name: str,
    ) -> dict:
        """
        Return complete model details.
        """

        return model_repository.get_by_name(
            model_name
        )

    def register_model(
        self,
        name: str,
        version: str,
        model_path: str,
        metrics: dict | None = None,
    ) -> int:
        """
        Register a trained model.
        """

        return model_repository.create(
            name=name,
            version=version,
            model_path=model_path,
            metrics=metrics or {},
        )

    def update_model(
        self,
        model_id: int,
        **kwargs,
    ) -> bool:
        """
        Update model information.
        """

        return model_repository.update(
            model_id,
            **kwargs,
        )

    def activate_model(
        self,
        model_name: str,
    ):

        model = model_repository.get_by_name(
            model_name
        )

        if model is None:
            return False

        return model_repository.activate(
            model["id"]
        )

    def archive_model(
        self,
        model_name: str,
    ):

        model = model_repository.get_by_name(
            model_name
        )

        if model is None:
            return False

        return model_repository.archive(
            model["id"]
        )

    def delete_model(
        self,
        model_name: str,
    ):

        model = model_repository.get_by_name(
            model_name
        )

        if model is None:
            return False

        return model_repository.delete_model(
            model["id"]
        )

    def get_active_model(self) -> dict | None:
        """
        Return currently active model.
        """

        return model_repository.get_active()

    def model_exists(
        self,
        model_name: str,
    ) -> bool:
        """
        Check if model exists.
        """

        return model_repository.exists(
            model_name
        )

    def get_best_model(self) -> dict | None:
        """
        Return best performing model.
        """

        return model_repository.get_best_model()


model_service = ModelService()