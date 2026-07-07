"""
=========================================================
LabVisionAI
OCR Engine

Author  : Aishwarya Kumar Singh
Version : 1.0.0

High-level OCR engine wrapper.
=========================================================
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from src.core.ocr.base_ocr_engine import BaseOCREngine
from src.core.ocr.paddleocr_engine import PaddleOCREngine
from src.core.postprocessing import postprocessor


class OCREngine:
    """High-level OCR engine."""

    def __init__(self) -> None:

        self._engine: BaseOCREngine | None = None

    def load(self) -> None:
        """
        Load OCR engine.
        """

        if self._engine is None:

            self._engine = PaddleOCREngine()

            self._engine.initialize()

    @property
    def loaded(self) -> bool:
        """
        Check whether OCR engine is loaded.
        """

        return self._engine is not None

    def recognize(
        self,
        image: str | Path | Any,
    ) -> list[dict]:
        """
        Recognize text from image.

        Returns
        -------
        list[dict]
        """

        if not self.loaded:
            self.load()

        return self._engine.recognize(image)

    def recognize_regions(
        self,
        image: str | Path | Any,
        regions: list[dict],
    ) -> list[dict]:
        """
        Perform OCR on detected regions.
        """

        if not self.loaded:
            self.load()

        return self._engine.recognize_regions(
            image=image,
            regions=regions,
        )

    def process(
        self,
        image: str | Path |Any,
    ) -> dict:
        """
        Complete OCR processing.

        Returns
        -------
        {
            table,
            summary,
            validation_errors
        }
        """

        records = self.recognize(image)

        return postprocessor.process(records)

    def process_regions(
        self,
        image: str | Path | Any,
        regions: list[dict],
    ) -> dict:
        """
        OCR detected regions and return processed output.
        """

        records = self.recognize_regions(
            image=image,
            regions=regions,
        )

        return postprocessor.process(records)

    def unload(self) -> None:
        """
        Release OCR engine.
        """

        self._engine = None

    def reload(self) -> None:
        """
        Reload OCR engine.
        """

        self.unload()

        self.load()


ocr_engine = OCREngine()