"""
=========================================================
LabVisionAI
Deployment Service

Author  : Aishwarya Kumar Singh
Version : 2.0.0

Business logic for model deployment.
=========================================================
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from src.database.repositories.deployment_repository import (
    deployment_repository,
)

from src.database.repositories.model_repository import (
    model_repository,
)

from src.training.trainer import trainer


class DeploymentService:
    """Deployment management service."""

    # ---------------------------------------------------------
    # Statistics
    # ---------------------------------------------------------

    def get_statistics(
        self,
    ) -> dict[str, Any]:
        """
        Return deployment statistics.
        """

        return (
            deployment_repository.get_statistics()
        )

    # ---------------------------------------------------------
    # Active Deployment
    # ---------------------------------------------------------

    def get_active_deployment(
        self,
    ) -> dict | None:
        """
        Return active deployment.
        """

        return (
            deployment_repository.get_active()
        )

    # ---------------------------------------------------------
    # History
    # ---------------------------------------------------------

    def get_history(
        self,
    ) -> list[dict]:
        """
        Return deployment history.
        """

        return (
            deployment_repository.get_history()
        )

    # ---------------------------------------------------------
    # Deploy Model
    # ---------------------------------------------------------

    def deploy_model(
        self,
        model_name: str,
        confidence: float = 0.50,
        iou: float = 0.45,
    ) -> bool:
        """
        Deploy a trained model.
        """

        model = (
            model_repository.get_by_name(
                model_name
            )
        )

        if model is None:

            raise ValueError(
                f"Model '{model_name}' not found."
            )

        weights = Path(
            model["model_path"]
        )

        if not weights.exists():

            raise FileNotFoundError(
                f"{weights} does not exist."
            )

        trainer.load_weights(
            weights
        )

        deployment_repository.stop_all()

        return deployment_repository.deploy(
            model_name=model_name,
            model_path=str(weights),
            version=model["version"],
            confidence=confidence,
            iou=iou,
        )

    # ---------------------------------------------------------
    # Prediction
    # ---------------------------------------------------------

    def predict(
        self,
        image_path: str | Path,
        confidence: float = 0.25,
    ):
        """
        Run inference using the
        currently deployed model.
        """

        deployment = (
            self.get_active_deployment()
        )

        if deployment is None:

            raise RuntimeError(
                "No deployed model."
            )

        trainer.load_weights(
            deployment["model_path"]
        )

        return trainer.predict(
            source=image_path,
            confidence=confidence,
        )
        
    # ---------------------------------------------------------
    # Export
    # ---------------------------------------------------------

    def export_model(
        self,
        export_format: str = "onnx",
    ) -> str:
        """
        Export the currently deployed model.
        """

        deployment = (
            self.get_active_deployment()
        )

        if deployment is None:

            raise RuntimeError(
                "No deployed model."
            )

        trainer.load_weights(
            deployment["model_path"]
        )

        return trainer.export(
            format=export_format
        )

    # ---------------------------------------------------------
    # Benchmark
    # ---------------------------------------------------------

    def benchmark(
        self,
        image_path: str | Path,
    ) -> dict:
        """
        Benchmark deployed model.
        """

        deployment = (
            self.get_active_deployment()
        )

        if deployment is None:

            raise RuntimeError(
                "No deployed model."
            )

        trainer.load_weights(
            deployment["model_path"]
        )

        return trainer.benchmark(
            image=image_path
        )

    # ---------------------------------------------------------
    # Configuration
    # ---------------------------------------------------------

    def update_configuration(
        self,
        confidence: float,
        iou: float,
    ) -> bool:
        """
        Update deployment configuration.
        """

        return (
            deployment_repository.update_configuration(
                confidence=confidence,
                iou=iou,
            )
        )

    def get_configuration(
        self,
    ) -> dict:
        """
        Return deployment configuration.
        """

        return (
            deployment_repository.get_configuration()
        )

    # ---------------------------------------------------------
    # Deployment Status
    # ---------------------------------------------------------

    def is_deployed(
        self,
    ) -> bool:
        """
        Check whether a model is deployed.
        """

        return (
            self.get_active_deployment()
            is not None
        )

    def stop_deployment(
        self,
    ) -> bool:
        """
        Stop active deployment.
        """

        return (
            deployment_repository.stop_all()
        )

    def undeploy(
        self,
    ) -> bool:
        """
        Remove active deployment.
        """

        return (
            deployment_repository.stop_all()
        )

    # ---------------------------------------------------------
    # Models
    # ---------------------------------------------------------

    def get_models(
        self,
    ) -> list[dict]:
        """
        Return all trained models.
        """

        return model_repository.get_all()

    def get_model(
        self,
        model_name: str,
    ) -> dict | None:
        """
        Return a trained model.
        """

        return (
            model_repository.get_by_name(
                model_name
            )
        )
        
    # ---------------------------------------------------------
    # Validation
    # ---------------------------------------------------------

    def validate_deployment(
        self,
    ) -> dict:
        """
        Validate the currently deployed model.
        """

        deployment = (
            self.get_active_deployment()
        )

        if deployment is None:

            return {
                "valid": False,
                "message": "No active deployment.",
            }

        model_path = Path(
            deployment["model_path"]
        )

        if not model_path.exists():

            return {
                "valid": False,
                "message": "Model weights not found.",
            }

        return {
            "valid": True,
            "model_name": deployment[
                "model_name"
            ],
            "version": deployment[
                "version"
            ],
            "model_path": str(
                model_path
            ),
        }

    # ---------------------------------------------------------
    # Deployment Summary
    # ---------------------------------------------------------

    def summary(
        self,
    ) -> dict:
        """
        Return deployment summary.
        """

        deployment = (
            self.get_active_deployment()
        )

        if deployment is None:

            return {
                "deployed": False,
            }

        configuration = (
            self.get_configuration()
        )

        return {
            "deployed": True,
            "model_name": deployment.get(
                "model_name"
            ),
            "version": deployment.get(
                "version"
            ),
            "model_path": deployment.get(
                "model_path"
            ),
            "confidence": configuration.get(
                "confidence",
                0.50,
            ),
            "iou": configuration.get(
                "iou",
                0.45,
            ),
        }


deployment_service = DeploymentService()