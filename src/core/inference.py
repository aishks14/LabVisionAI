"""
=========================================================
LabVisionAI
Core Inference Wrapper

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Compatibility wrapper around the main OCR pipeline.

The actual implementation resides in:
    src.core.pipeline.inference

This wrapper exists to preserve backward compatibility
for modules importing:
    from src.core.inference import ocr_pipeline
=========================================================
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from src.core.pipeline.inference import ocr_pipeline


class Inference:
    """
    Thin compatibility wrapper over OCRPipeline.
    """

    def process(
        self,
        document: str | Path,
    ) -> dict:
        """
        Execute complete OCR pipeline.
        """
        return ocr_pipeline.process(document)

    def export(
        self,
        dataframe,
        output_path: str | Path,
        file_format: str = "csv",
    ):
        """
        Export processed results.
        """
        return ocr_pipeline.export(
            dataframe=dataframe,
            output_path=output_path,
            file_format=file_format,
        )

    def health(self) -> dict:
        """
        Return pipeline health.
        """
        return ocr_pipeline.health()


# Backward compatible singleton
inference = Inference()

# Direct compatibility alias
pipeline = ocr_pipeline

__all__ = [
    "Inference",
    "inference",
    "ocr_pipeline",
    "pipeline",
]