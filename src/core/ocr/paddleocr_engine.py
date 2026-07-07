"""
=========================================================
LabVisionAI
Paddle OCR Engine

Author  : Aishwarya Kumar Singh
Version : 1.0.0

PaddleOCR implementation.
=========================================================
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import cv2
from paddleocr import PaddleOCR

from src.core.ocr.base_ocr_engine import BaseOCREngine


class PaddleOCREngine(BaseOCREngine):
    """PaddleOCR implementation."""

    def __init__(
        self,
        language: str = "en",
        use_gpu: bool = False,
        use_angle_cls: bool = True,
    ) -> None:

        super().__init__(
            language=language,
            use_gpu=use_gpu,
        )

        self.use_angle_cls = use_angle_cls

    # =====================================================
    # Initialization
    # =====================================================

    def initialize(self) -> None:
        """
        Initialize PaddleOCR.
        """

        if self.engine is not None:
            return

        device = "gpu" if self.use_gpu else "cpu"
        self.engine = PaddleOCR(
            lang=self.language,
            device=device,
        )
    # =====================================================
    # Helpers
    # =====================================================

    def _load_image(
        self,
        image: str | Path | Any,
    ):

        if isinstance(image, (str, Path)):
            image = cv2.imread(str(image))

        if image is None:
            raise ValueError(
                "Unable to load image."
            )

        return image

    def _parse_result(
        self,
        result,
    ) -> list[dict]:
        """
        Convert PaddleOCR output into the project's
        standardized format.
        """

        records = []

        if not result:
            return records

        for line in result:

            if line is None:
                continue

            for item in line:

                bbox = item[0]
                text = item[1][0]
                confidence = float(item[1][1])

                x_coordinates = [p[0] for p in bbox]
                y_coordinates = [p[1] for p in bbox]

                records.append(
                    {
                        "text": text,
                        "confidence": confidence,
                        "bbox": [
                            min(x_coordinates),
                            min(y_coordinates),
                            max(x_coordinates),
                            max(y_coordinates),
                        ],
                    }
                )

        return records

    # =====================================================
    # OCR
    # =====================================================

    def recognize(
        self,
        image: str | Path | Any,
    ) -> list[dict]:
        """
        Perform OCR on the entire image.
        """

        if not self.initialized:
            self.initialize()

        image = self._load_image(image)

        result = self.engine.ocr(
            image,
            cls=self.use_angle_cls,
        )

        return self._parse_result(result)

    def recognize_regions(
        self,
        image: str | Path | Any,
        regions: list[dict],
    ) -> list[dict]:
        """
        Perform OCR on detected regions only.
        """

        if not self.initialized:
            self.initialize()

        image = self._load_image(image)

        records = []

        for region in regions:

            x1, y1, x2, y2 = map(
                int,
                region["bbox"],
            )

            crop = image[
                y1:y2,
                x1:x2,
            ]

            if crop.size == 0:
                continue

            result = self.engine.ocr(
                crop,
                cls=self.use_angle_cls,
            )

            parsed = self._parse_result(result)

            for record in parsed:

                record["label"] = region.get(
                    "label",
                    "Unknown",
                )

                record["region_confidence"] = region.get(
                    "confidence",
                    0.0,
                )

            records.extend(parsed)

        return records

    # =====================================================
    # Information
    # =====================================================

    def summary(
        self,
    ) -> dict:
        """
        Return OCR engine information.
        """

        return {
            "engine": "PaddleOCR",
            "language": self.language,
            "gpu": self.use_gpu,
            "angle_classifier": self.use_angle_cls,
            "initialized": self.initialized,
        }