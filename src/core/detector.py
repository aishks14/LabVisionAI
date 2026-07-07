"""
=========================================================
LabVisionAI
Detector

Author  : Aishwarya Kumar Singh
Version : 1.0.0

High-level detector wrapper.
=========================================================
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from src.core.detection.detector_factory import DetectorFactory
from src.services.deployment_service import deployment_service


class Detector:
    """High-level object detector."""

    def __init__(self) -> None:

        self._detector = None

    def load(self) -> None:
        """
        Load the currently deployed detector.
        """

        deployment = deployment_service.get_active_deployment()

        if deployment is None:
            raise RuntimeError(
                "No active deployment found."
            )

        self._detector = DetectorFactory.create(
            detector_name="yolo",
            model_path=deployment["model_path"],
            confidence=deployment.get(
                "confidence",
                0.50,
            ),
            iou=deployment.get(
                "iou",
                0.45,
            ),
        )

        self._detector.load_model()

    def detect(
        self,
        image: str | Path | Any,
    ) -> list[dict]:
        """
        Detect objects in an image.
        """

        if self._detector is None:
            self.load()

        return self._detector.detect(image)

    def reload(self) -> None:
        """
        Reload the active detector.
        """

        self._detector = None
        self.load()

    def set_thresholds(
        self,
        confidence: float,
        iou: float,
    ) -> None:
        """
        Update detection thresholds.
        """

        if self._detector is None:
            self.load()

        self._detector.set_confidence(
            confidence
        )

        self._detector.set_iou(
            iou
        )

    def configuration(self) -> dict:
        """
        Return detector configuration.
        """

        if self._detector is None:
            self.load()

        return self._detector.get_configuration()

    @property
    def loaded(self) -> bool:
        """
        Check whether detector is loaded.
        """

        return (
            self._detector is not None
            and self._detector.loaded
        )


detector = Detector()