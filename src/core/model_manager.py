"""
=========================================================
LabVisionAI
Model Manager

Author  : Aishwarya Kumar Singh
Version : 2.0.0

Centralized AI model manager.
=========================================================
"""

from __future__ import annotations

from pathlib import Path
import numpy as np
from typing import Any

from ultralytics import YOLO

from src.services.deployment_service import (
    deployment_service,
)


class ModelManager:
    """Central manager for AI models."""

    def __init__(self) -> None:

        self._detector = None
        self._ocr_engine = None

        self._yolo_model = None
        self._active_model = None
        self._active_weights = None

    # =====================================================
    # Detector
    # =====================================================

    def set_detector(
        self,
        detector: Any,
    ) -> None:
        """
        Register detector instance.
        """

        self._detector = detector

    def get_detector(
        self,
    ) -> Any:
        """
        Return detector instance.
        """

        return self._detector

    def detector_loaded(
        self,
    ) -> bool:
        """
        Check whether detector is loaded.
        """

        return self._detector is not None

    def unload_detector(
        self,
    ) -> None:
        """
        Unload detector.
        """

        self._detector = None

    # =====================================================
    # OCR Engine
    # =====================================================

    def set_ocr_engine(
        self,
        engine: Any,
    ) -> None:
        """
        Register OCR engine.
        """

        self._ocr_engine = engine

    def get_ocr_engine(
        self,
    ) -> Any:
        """
        Return OCR engine.
        """

        return self._ocr_engine

    def ocr_loaded(
        self,
    ) -> bool:
        """
        Check whether OCR engine is loaded.
        """

        return self._ocr_engine is not None

    def unload_ocr_engine(
        self,
    ) -> None:
        """
        Unload OCR engine.
        """

        self._ocr_engine = None

    # =====================================================
    # YOLO Model
    # =====================================================

    def load_model(
        self,
        weights: str | Path,
    ) -> YOLO:
        """
        Load a YOLO model.
        """

        weights = Path(weights)

        if not weights.exists():

            raise FileNotFoundError(
                f"{weights} does not exist."
            )

        if (
            self._yolo_model is not None
            and self._active_weights == weights
        ):

            return self._yolo_model

        self._yolo_model = YOLO(
            str(weights)
        )

        self._active_weights = weights

        return self._yolo_model

    def get_model(
        self,
    ) -> YOLO | None:
        """
        Return loaded YOLO model.
        """

        return self._yolo_model

    def model_loaded(
        self,
    ) -> bool:
        """
        Check whether a YOLO model is loaded.
        """

        return self._yolo_model is not None
    
    def unload_model(
        self,
    ) -> None:
        """
        Unload the currently loaded YOLO model.
        """

        self._yolo_model = None
        self._active_weights = None
        self._active_model = None

    # =====================================================
    # Active Deployment
    # =====================================================

    def load_active_model(
        self,
    ) -> YOLO:
        """
        Load the currently deployed model.
        """

        deployment = (
            deployment_service.get_active_deployment()
        )

        if deployment is None:

            raise RuntimeError(
                "No active deployment found."
            )

        self._active_model = deployment

        return self.load_model(
            deployment["model_path"]
        )

    def get_active_model(
        self,
    ) -> dict | None:
        """
        Return active deployment metadata.
        """

        return self._active_model

    def active_model_name(
        self,
    ) -> str | None:
        """
        Return active model name.
        """

        if self._active_model is None:

            return None

        return self._active_model.get(
            "model_name"
        )

    def active_version(
        self,
    ) -> str | None:
        """
        Return deployed model version.
        """

        if self._active_model is None:

            return None

        return self._active_model.get(
            "version"
        )

    def active_weights(
        self,
    ) -> str | None:
        """
        Return active model weights.
        """

        if self._active_weights is None:

            return None

        return str(
            self._active_weights
        )

    # =====================================================
    # Prediction
    # =====================================================

    def predict(
        self,
        source,
        confidence: float = 0.25,
        **kwargs,
    ):
        """
        Run inference using the loaded model.
        """

        if not self.model_loaded():
            self.load_active_model()

        if isinstance(source, np.ndarray):
            input_source = source

        elif isinstance(source, Path):
            input_source = str(source)

        else:
            input_source = source

        return self._yolo_model.predict(
            source=input_source,
            conf=confidence,
            **kwargs,
        )

    # =====================================================
    # Model Information
    # =====================================================

    def model_summary(
        self,
    ) -> dict:
        """
        Return information about the
        currently loaded model.
        """

        return {
            "loaded": self.model_loaded(),
            "model_name": self.active_model_name(),
            "version": self.active_version(),
            "weights": self.active_weights(),
        }
        
        # =====================================================
    # Factory Helpers
    # =====================================================

    def load_detector(
        self,
        detector_factory,
        model_path: str | Path,
        **kwargs,
    ):
        """
        Create and cache detector instance.
        """

        if self.detector_loaded():

            return self._detector

        detector = detector_factory.create(
            model_path=model_path,
            **kwargs,
        )

        detector.load_model()

        self.set_detector(
            detector
        )

        return detector

    def load_ocr(
        self,
        ocr_factory,
        **kwargs,
    ):
        """
        Create and cache OCR engine.
        """

        if self.ocr_loaded():

            return self._ocr_engine

        engine = ocr_factory.create(
            **kwargs,
        )

        self.set_ocr_engine(
            engine
        )

        return engine

    # =====================================================
    # General
    # =====================================================

    def unload_all(
        self,
    ) -> None:
        """
        Unload every cached model.
        """

        self.unload_detector()
        self.unload_ocr_engine()
        self.unload_model()

    def status(
        self,
    ) -> dict:
        """
        Return model manager status.
        """

        return {
            "detector_loaded":
                self.detector_loaded(),
            "ocr_loaded":
                self.ocr_loaded(),
            "model_loaded":
                self.model_loaded(),
            "active_model":
                self.active_model_name(),
            "active_version":
                self.active_version(),
            "weights":
                self.active_weights(),
            "ready":
                self.is_ready(),
        }

    def is_ready(
        self,
    ) -> bool:
        """
        Check whether the complete
        inference pipeline is ready.
        """

        return (
            self.model_loaded()
            and self.detector_loaded()
            and self.ocr_loaded()
        )


model_manager = ModelManager()