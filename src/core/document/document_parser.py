"""
=========================================================
LabVisionAI
Document Parser

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Load and parse documents for OCR processing.
=========================================================
"""

from __future__ import annotations

from pathlib import Path

import cv2
import fitz  # PyMuPDF
import numpy as np


class DocumentParser:
    """Parse supported documents into images."""

    SUPPORTED_IMAGES = {
        ".jpg",
        ".jpeg",
        ".png",
        ".bmp",
        ".tif",
        ".tiff",
    }

    SUPPORTED_PDFS = {
        ".pdf",
    }

    # =====================================================
    # Validation
    # =====================================================

    def is_supported(
        self,
        file_path: str | Path,
    ) -> bool:
        """
        Check whether document type is supported.
        """

        suffix = Path(file_path).suffix.lower()

        return (
            suffix in self.SUPPORTED_IMAGES
            or suffix in self.SUPPORTED_PDFS
        )

    # =====================================================
    # Public API
    # =====================================================

    def parse(
        self,
        file_path: str | Path,
    ) -> list[np.ndarray]:
        """
        Parse a document into one or more images.
        """

        file_path = Path(file_path)

        if not file_path.exists():
            raise FileNotFoundError(file_path)

        suffix = file_path.suffix.lower()

        if suffix in self.SUPPORTED_IMAGES:
            return [self._load_image(file_path)]

        if suffix in self.SUPPORTED_PDFS:
            return self._load_pdf(file_path)

        raise ValueError(
            f"Unsupported document type: {suffix}"
        )

    # =====================================================
    # Image
    # =====================================================

    def _load_image(
        self,
        file_path: Path,
    ) -> np.ndarray:
        """
        Load image using OpenCV.
        """

        image = cv2.imread(str(file_path))

        if image is None:
            raise ValueError(
                f"Unable to load image: {file_path}"
            )

        return image

    # =====================================================
    # PDF
    # =====================================================

    def _load_pdf(
        self,
        file_path: Path,
    ) -> list[np.ndarray]:
        """
        Convert PDF pages into images.
        """

        document = fitz.open(file_path)

        images = []

        try:

            for page in document:

                pixmap = page.get_pixmap(
                    dpi=300,
                )

                image = np.frombuffer(
                    pixmap.samples,
                    dtype=np.uint8,
                ).reshape(
                    pixmap.height,
                    pixmap.width,
                    pixmap.n,
                )

                if pixmap.n == 4:
                    image = cv2.cvtColor(
                        image,
                        cv2.COLOR_RGBA2BGR,
                    )
                else:
                    image = cv2.cvtColor(
                        image,
                        cv2.COLOR_RGB2BGR,
                    )

                images.append(image)

        finally:
            document.close()

        return images

    # =====================================================
    # Information
    # =====================================================

    def page_count(
        self,
        file_path: str | Path,
    ) -> int:
        """
        Return number of pages/images.
        """

        file_path = Path(file_path)

        if file_path.suffix.lower() in self.SUPPORTED_IMAGES:
            return 1

        if file_path.suffix.lower() == ".pdf":

            document = fitz.open(file_path)

            try:
                return len(document)
            finally:
                document.close()

        return 0


document_parser = DocumentParser()