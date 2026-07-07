"""
=========================================================
LabVisionAI
Image Preprocessing

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Image preprocessing pipeline for OCR.
=========================================================
"""

from __future__ import annotations

from pathlib import Path

import cv2
import numpy as np


class ImagePreprocessor:
    """Image preprocessing pipeline."""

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

    def resize(
        self,
        image: np.ndarray,
        width: int | None = None,
        height: int | None = None,
    ) -> np.ndarray:
        """
        Resize image while preserving aspect ratio.
        """

        if width is None and height is None:
            return image

        h, w = image.shape[:2]

        if width is not None:

            ratio = width / w

            dimension = (
                width,
                int(h * ratio),
            )

        else:

            ratio = height / h

            dimension = (
                int(w * ratio),
                height,
            )

        return cv2.resize(
            image,
            dimension,
            interpolation=cv2.INTER_AREA,
        )

    def grayscale(
        self,
        image: np.ndarray,
    ) -> np.ndarray:
        """
        Convert image to grayscale.
        """

        return cv2.cvtColor(
            image,
            cv2.COLOR_BGR2GRAY,
        )

    def denoise(
        self,
        image: np.ndarray,
    ) -> np.ndarray:
        """
        Remove image noise.
        """

        return cv2.fastNlMeansDenoising(
            image,
            None,
            10,
            7,
            21,
        )

    def gaussian_blur(
        self,
        image: np.ndarray,
        kernel_size: tuple[int, int] = (5, 5),
    ) -> np.ndarray:
        """
        Apply Gaussian blur.
        """

        return cv2.GaussianBlur(
            image,
            kernel_size,
            0,
        )

    def threshold(
        self,
        image: np.ndarray,
    ) -> np.ndarray:
        """
        Apply adaptive thresholding.
        """

        return cv2.adaptiveThreshold(
            image,
            255,
            cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
            cv2.THRESH_BINARY,
            31,
            10,
        )

    def equalize(
        self,
        image: np.ndarray,
    ) -> np.ndarray:
        """
        Improve image contrast.
        """

        return cv2.equalizeHist(
            image,
        )

    def sharpen(
        self,
        image: np.ndarray,
    ) -> np.ndarray:
        """
        Sharpen image.
        """

        kernel = np.array(
            [
                [0, -1, 0],
                [-1, 5, -1],
                [0, -1, 0],
            ]
        )

        return cv2.filter2D(
            image,
            -1,
            kernel,
        )

    def normalize(
        self,
        image: np.ndarray,
    ) -> np.ndarray:
        """
        Normalize pixel values.
        """

        return cv2.normalize(
            image,
            None,
            0,
            255,
            cv2.NORM_MINMAX,
        )

    def preprocess(
        self,
        image: str | Path | np.ndarray,
    ) -> np.ndarray:
        """
        Execute complete preprocessing pipeline.
        """
        image = self.load(image)
        image = self.grayscale(image)
        image = self.denoise(image)
        image = self.equalize(image)
        image = self.sharpen(image)
        image = self.threshold(image)
        image = self.normalize(image)

        return image


preprocessor = ImagePreprocessor()