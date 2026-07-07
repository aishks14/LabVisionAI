"""
=========================================================
LabVisionAI
Base OCR Engine

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Abstract base class for OCR engines.
=========================================================
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any


class BaseOCREngine(ABC):
    """Abstract base class for OCR engines."""

    def __init__(
        self,
        language: str = "en",
        use_gpu: bool = False,
    ) -> None:

        self.language = language
        self.use_gpu = use_gpu
        self.engine = None

    # =====================================================
    # Initialization
    # =====================================================

    @abstractmethod
    def initialize(self) -> None:
        """
        Initialize OCR engine.
        """
        raise NotImplementedError

    # =====================================================
    # OCR
    # =====================================================

    @abstractmethod
    def recognize(
        self,
        image: str | Path | Any,
    ) -> list[dict]:
        """
        Perform OCR on an image.

        Returns
        -------
        list[dict]
        """
        raise NotImplementedError

    @abstractmethod
    def recognize_regions(
        self,
        image: str | Path | Any,
        regions: list[dict],
    ) -> list[dict]:
        """
        Perform OCR only on detected regions.
        """
        raise NotImplementedError

    # =====================================================
    # Configuration
    # =====================================================

    def set_language(
        self,
        language: str,
    ) -> None:
        """
        Update OCR language.
        """

        self.language = language

    def enable_gpu(
        self,
        enabled: bool = True,
    ) -> None:
        """
        Enable or disable GPU.
        """

        self.use_gpu = enabled

    def configuration(self) -> dict:
        """
        Return OCR configuration.
        """

        return {
            "language": self.language,
            "use_gpu": self.use_gpu,
            "initialized": self.initialized,
        }

    # =====================================================
    # Information
    # =====================================================

    @property
    def initialized(self) -> bool:
        """
        Check whether OCR engine is initialized.
        """

        return self.engine is not None