"""
=========================================================
LabVisionAI
YOLO Detector

Author  : Aishwarya Kumar Singh
Version : 2.0.0

YOLO implementation of BaseDetector using
Ultralytics.
=========================================================
"""

from __future__ import annotations

from pathlib import Path

from ultralytics import YOLO

from src.core.base_detector import BaseDetector


class YOLODetector(BaseDetector):
    """YOLO object detector."""

    def __init__(
        self,
        model_path: str | Path | None = None,
        confidence: float = 0.50,
        iou: float = 0.45,
        device: str = "cpu",
    ) -> None:

        super().__init__(
            model_path=model_path,
            confidence=confidence,
            iou=iou,
            device=device,
        )

    # =====================================================
    # Model
    # =====================================================

    def load_model(self) -> None:
        """
        Load YOLO model.
        """

        if self.model is not None:
            return

        if self.model_path is None:
            raise ValueError(
                "Model path not specified."
            )

        self.model = YOLO(
            str(self.model_path)
        )

    # =====================================================
    # Inference
    # =====================================================

    def detect(
        self,
        image,
    ) -> list[dict]:
        """
        Detect objects.
        """

        if self.model is None:
            self.load_model()

        results = self.model.predict(
            source=image,
            conf=self.confidence,
            iou=self.iou,
            device=self.device,
            verbose=False,
        )

        detections = []

        for result in results:

            names = result.names

            for box in result.boxes:

                cls = int(box.cls.item())

                detections.append(
                    {
                        "label": names[cls],
                        "confidence": float(
                            box.conf.item()
                        ),
                        "bbox": [
                            float(v)
                            for v in box.xyxy[0].tolist()
                        ],
                    }
                )

        return detections

    # =====================================================
    # Training
    # =====================================================

    def train(
        self,
        dataset_path: str | Path,
        **kwargs,
    ) -> dict:
        """
        Train YOLO model.
        """

        if self.model is None:
            self.load_model()

        result = self.model.train(
            data=str(dataset_path),
            **kwargs,
        )

        return {
            "status": "completed",
            "result": result,
        }

    # =====================================================
    # Validation
    # =====================================================

    def validate(
        self,
        dataset_path: str | Path,
    ) -> dict:
        """
        Validate model.
        """

        if self.model is None:
            self.load_model()

        metrics = self.model.val(
            data=str(dataset_path)
        )

        return {
            "map50": getattr(
                metrics.box,
                "map50",
                0.0,
            ),
            "map": getattr(
                metrics.box,
                "map",
                0.0,
            ),
            "precision": getattr(
                metrics.box,
                "mp",
                0.0,
            ),
            "recall": getattr(
                metrics.box,
                "mr",
                0.0,
            ),
        }

    # =====================================================
    # Export
    # =====================================================

    def export(
        self,
        output_path: str | Path,
    ) -> str:
        """
        Export trained model.
        """

        if self.model is None:
            self.load_model()

        exported = self.model.export(
            format="onnx"
        )

        return str(exported)

    # =====================================================
    # Information
    # =====================================================

    def summary(self) -> dict:
        """
        Return detector information.
        """

        return {
            "type": "YOLO",
            "model_path": str(self.model_path),
            "confidence": self.confidence,
            "iou": self.iou,
            "device": self.device,
            "loaded": self.loaded,
        }
        
    # =====================================================
    # Unload
    # =====================================================

    def unload_model(
        self,
    ) -> None:
        """
        Release detector resources.
        """

        self.model = None