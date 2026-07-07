"""
=========================================================
LabVisionAI
Base Detector

Author  : Aishwarya Kumar Singh
Version : 2.0.0

Abstract interface for object detection models.

All object detectors must inherit from this class.

=========================================================
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any


class BaseDetector(ABC):
    """Abstract base class for object detectors."""

    def __init__(
        self,
        model_path: str | Path,
        confidence: float = 0.50,
        iou: float = 0.45,
        device: str = "cpu",
    ) -> None:
        self.model_path = Path(model_path)
        self.confidence = confidence
        self.iou = iou
        self.device = device
        self.model = None

    @abstractmethod
    def load_model(self) -> None:
        """
        Load the trained detection model.
        """
        raise NotImplementedError

    @abstractmethod
    def detect(
        self,
        image: Any,
    ) -> list[dict]:
        """
        Detect objects in an image.

        Returns
        -------
        List[dict]

        Example

        [
            {
                "label": "patient_name",
                "confidence": 0.98,
                "bbox": [x1, y1, x2, y2]
            }
        ]
        """
        raise NotImplementedError

    @abstractmethod
    def unload_model(self) -> None:
        """
        Release detector resources.
        """
        raise NotImplementedError

    @property
    def model_file(self) -> Path:
        return self.model_path

    @property
    def confidence_threshold(self) -> float:
        return self.confidence

    def set_confidence(
        self,
        confidence: float,
    ) -> None:
        self.confidence = confidence
        
    def set_iou(
        self,
        iou: float,
    ) -> None:
        self.iou = iou
        
    @property
    def loaded(self) -> bool:
        return self.model is not None
    
    def get_configuration(self) -> dict:
        return {
            "model_path": str(self.model_path),
            "confidence": self.confidence,
            "iou": self.iou,
            "device": self.device,
        }