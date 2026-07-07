"""
=========================================================
LabVisionAI
Dataset Augmentation

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Image augmentation utilities for training datasets.
=========================================================
"""

from __future__ import annotations
from pathlib import Path

try:
    import albumentations as A  # type: ignore[reportMissingImports]
except ImportError as exc:
    raise ImportError(
        "albumentations is required for DataAugmentation. "
        "Install it with `pip install albumentations`."
    ) from exc

import cv2
import numpy as np


class DataAugmentation:
    """Image augmentation pipeline."""

    def __init__(self) -> None:

        self.pipeline = A.Compose(
            [
                A.HorizontalFlip(p=0.5),
                A.VerticalFlip(p=0.2),
                A.Rotate(
                    limit=15,
                    border_mode=cv2.BORDER_CONSTANT,
                    p=0.5,
                ),
                A.RandomBrightnessContrast(
                    brightness_limit=0.2,
                    contrast_limit=0.2,
                    p=0.5,
                ),
                A.GaussNoise(
                    std_range=(0.02, 0.08),
                    p=0.3,
                ),
                A.GaussianBlur(
                    blur_limit=(3, 5),
                    p=0.2,
                ),
                A.CLAHE(
                    clip_limit=2.0,
                    tile_grid_size=(8, 8),
                    p=0.3,
                ),
            ]
        )

    # =====================================================
    # Image Loading
    # =====================================================

    def load(
        self,
        image: str | Path | np.ndarray,
    ) -> np.ndarray:
        """
        Load image.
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
    # Augmentation
    # =====================================================

    def augment(
        self,
        image: str | Path | np.ndarray,
    ) -> np.ndarray:
        """
        Apply augmentation pipeline.
        """

        image = self.load(image)

        augmented = self.pipeline(
            image=image
        )

        return augmented["image"]

    def augment_multiple(
        self,
        image: str | Path | np.ndarray,
        count: int = 5,
    ) -> list[np.ndarray]:
        """
        Generate multiple augmented images.
        """

        image = self.load(image)

        return [
            self.pipeline(image=image)["image"]
            for _ in range(count)
        ]

    # =====================================================
    # Save
    # =====================================================

    def save(
        self,
        image: np.ndarray,
        output_path: str | Path,
    ) -> Path:
        """
        Save image.
        """

        output_path = Path(output_path)

        cv2.imwrite(
            str(output_path),
            image,
        )

        return output_path


augmentation = DataAugmentation()