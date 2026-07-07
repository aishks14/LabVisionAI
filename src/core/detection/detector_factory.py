"""
=========================================================
LabVisionAI
Detector Factory

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Factory for creating detector instances.
=========================================================
"""

from __future__ import annotations

from pathlib import Path

from src.core.base_detector import BaseDetector
from src.core.detection.yolo_detector import YOLODetector


class DetectorFactory:
    """Factory for object detectors."""

    _SUPPORTED_DETECTORS = {
        "yolo": YOLODetector,
    }

    @classmethod
    def create(
        cls,
        detector_name: str = "yolo",
        model_path: str | Path | None = None,
        confidence: float = 0.50,
        iou: float = 0.45,
        device: str = "cpu",
    ) -> BaseDetector:
        """
        Create detector instance.
        """

        detector_name = detector_name.lower()

        detector_class = cls._SUPPORTED_DETECTORS.get(
            detector_name
        )

        if detector_class is None:
            raise ValueError(
                f"Unsupported detector: {detector_name}"
            )

        return detector_class(
            model_path=model_path,
            confidence=confidence,
            iou=iou,
            device=device,
        )

    @classmethod
    def supported_detectors(
        cls,
    ) -> list[str]:
        """
        Return supported detector names.
        """

        return sorted(
            cls._SUPPORTED_DETECTORS.keys()
        )

    @classmethod
    def register(
        cls,
        name: str,
        detector_class: type[BaseDetector],
    ) -> None:
        """
        Register a new detector implementation.
        """

        cls._SUPPORTED_DETECTORS[
            name.lower()
        ] = detector_class