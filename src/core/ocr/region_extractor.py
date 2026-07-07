"""
=========================================================
LabVisionAI
Region Extractor

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Extract image regions from object detections.
=========================================================
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import cv2
import numpy as np


class RegionExtractor:
    """Extract image regions from detected objects."""

    def __init__(
        self,
        padding: int = 5,
    ) -> None:

        self.padding = padding

    # =====================================================
    # Image Loading
    # =====================================================

    def load_image(
        self,
        image: str | Path | np.ndarray,
    ) -> np.ndarray:
        """
        Load an image.
        """

        if isinstance(image, np.ndarray):
            return image

        image = cv2.imread(str(image))

        if image is None:
            raise FileNotFoundError(
                f"Unable to load image: {image}"
            )

        return image

    # =====================================================
    # Bounding Box Utilities
    # =====================================================

    def clip_bbox(
        self,
        bbox: list[float],
        width: int,
        height: int,
    ) -> tuple[int, int, int, int]:
        """
        Keep bounding box inside image boundaries.
        """

        x1, y1, x2, y2 = map(int, bbox)

        x1 = max(0, x1 - self.padding)
        y1 = max(0, y1 - self.padding)

        x2 = min(width, x2 + self.padding)
        y2 = min(height, y2 + self.padding)

        return x1, y1, x2, y2

    # =====================================================
    # Region Extraction
    # =====================================================

    def extract(
        self,
        image: str | Path | np.ndarray,
        detections: list[dict],
    ) -> list[dict]:
        """
        Extract all detected regions.
        """

        image = self.load_image(image)

        height, width = image.shape[:2]

        regions = []

        for detection in detections:

            bbox = detection.get("bbox")

            if bbox is None:
                continue

            x1, y1, x2, y2 = self.clip_bbox(
                bbox,
                width,
                height,
            )

            crop = image[
                y1:y2,
                x1:x2,
            ]

            if crop.size == 0:
                continue

            regions.append(
                {
                    "label": detection.get(
                        "label",
                        "Unknown",
                    ),
                    "confidence": detection.get(
                        "confidence",
                        0.0,
                    ),
                    "bbox": [
                        x1,
                        y1,
                        x2,
                        y2,
                    ],
                    "image": crop,
                }
            )

        return regions

    # =====================================================
    # Single Region
    # =====================================================

    def extract_one(
        self,
        image: str | Path | np.ndarray,
        bbox: list[float],
    ) -> np.ndarray:
        """
        Extract a single region.
        """

        image = self.load_image(image)

        height, width = image.shape[:2]

        x1, y1, x2, y2 = self.clip_bbox(
            bbox,
            width,
            height,
        )

        return image[
            y1:y2,
            x1:x2,
        ]

    # =====================================================
    # Visualization
    # =====================================================

    def draw_boxes(
        self,
        image: str | Path | np.ndarray,
        detections: list[dict],
    ) -> np.ndarray:
        """
        Draw bounding boxes on image.
        """

        image = self.load_image(image).copy()

        for detection in detections:

            x1, y1, x2, y2 = map(
                int,
                detection["bbox"],
            )

            label = detection.get(
                "label",
                "Object",
            )

            cv2.rectangle(
                image,
                (x1, y1),
                (x2, y2),
                (0, 255, 0),
                2,
            )

            cv2.putText(
                image,
                label,
                (x1, max(20, y1 - 5)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (0, 255, 0),
                2,
            )

        return image


region_extractor = RegionExtractor()