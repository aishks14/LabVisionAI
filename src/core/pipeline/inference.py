"""
=========================================================
LabVisionAI
OCR Pipeline

Author  : Aishwarya Kumar Singh
Version : 2.0.0

Complete end-to-end OCR pipeline.
=========================================================
"""

from __future__ import annotations
from pathlib import Path
from typing import Any
from src.core.detector import detector
from src.core.document.document_analyzer import (
    document_analyzer,
)
from src.core.document.document_parser import (
    document_parser,
)
from src.core.exporter import exporter
from src.core.model_manager import (
    model_manager,
)
from src.core.ocr.field_mapper import (
    field_mapper,
)
from src.core.ocr.region_extractor import (
    region_extractor,
)
from src.core.ocr.table_builder import (
    table_builder,
)
from src.core.ocr.text_normalizer import (
    text_normalizer,
)
from src.core.ocr_engine import (
    ocr_engine,
)
from src.core.postprocessing import (
    postprocessor,
)
from src.core.preprocessing import (
    preprocessor,
)

import cv2


class OCRPipeline:
    """Complete OCR pipeline."""

    def __init__(self) -> None:

        self.parser = document_parser
        self.analyzer = document_analyzer
        self.preprocessor = preprocessor

        self.detector = detector
        self.ocr_engine = ocr_engine

        self.region_extractor = (
            region_extractor
        )

        self.field_mapper = (
            field_mapper
        )

        self.text_normalizer = (
            text_normalizer
        )

        self.table_builder = (
            table_builder
        )

        self.postprocessor = (
            postprocessor
        )

        self.exporter = exporter

        self.model_manager = (
            model_manager
        )

    # =====================================================
    # Model
    # =====================================================

    def load_active_model(
        self,
    ):
        """
        Load currently deployed model.
        """

        return (
            self.model_manager.load_active_model()
        )

    def unload_model(
        self,
    ) -> None:
        """
        Release loaded model.
        """

        self.model_manager.unload_model()

    # =====================================================
    # Processing
    # =====================================================

    def process(
        self,
        document: str | Path,
        confidence: float = 0.25,
    ) -> dict:
        """
        Execute complete OCR pipeline.
        """

        self.load_active_model()

        pages = self.parser.parse(
            document
        )

        analysis = (
            self.analyzer.analyze(
                document
            )
        )
        page_results = []
        all_records = []
        total_detections = 0

        for page in pages:
            processed = (
                self.preprocessor.preprocess(
                    page
                )
            )

            if len(processed.shape) == 2:
                processed = cv2.cvtColor(
                    processed,
                    cv2.COLOR_GRAY2BGR,
                )

            self.detector.set_thresholds(
                confidence,
                0.45,
            )

            detections = self.detector.detect(
                processed,
            )

            total_detections += len(
                detections
            )

            regions = (
                self.region_extractor.extract(
                    processed,
                    detections,
                )
            )

            records = (
                self.ocr_engine.recognize_regions(
                    processed,
                    regions,
                )
            )

            records = (
                self.text_normalizer.normalize_records(
                    records
                )
            )

            records = (
                self.field_mapper.map_records(
                    records
                )
            )
            
            page_results.append(
                {
                    "page": len(
                        page_results
                    )
                    + 1,
                    "detections": detections,
                    "regions": regions,
                    "records": records,
                    "record_count": len(
                        records
                    ),
                }
            )

            all_records.extend(
                records
            )

        dataframe = (
            self.table_builder.build(
                all_records
            )
        )

        summary = (
            self.postprocessor.summarize(
                dataframe
            )
        )

        validation = (
            self.postprocessor.validate_dataframe(
                dataframe
            )
        )

        return {
            "analysis": analysis,
            "pages": page_results,
            "table": dataframe,
            "summary": summary,
            "validation_errors": validation,
            "total_pages": len(
                pages
            ),
            "total_records": len(
                all_records
            ),
            "total_detections": total_detections,
            "model": self.model_manager.model_summary(),
        }

    # =====================================================
    # Batch Processing
    # =====================================================

    def process_batch(
        self,
        documents: list[str | Path],
        confidence: float = 0.25,
    ) -> list[dict]:
        """
        Process multiple documents.
        """

        results = []

        for document in documents:

            results.append(
                self.process(
                    document=document,
                    confidence=confidence,
                )
            )

        return results

    # =====================================================
    # Prediction
    # =====================================================

    def predict(
        self,
        image: str | Path,
        confidence: float = 0.25,
    ):
        """
        Run object detection only.
        """

        self.load_active_model()

        return self.model_manager.predict(
            source=image,
            confidence=confidence,
        )

    # =====================================================
    # Export
    # =====================================================

    def export(
        self,
        dataframe,
        output_path: str | Path,
        file_format: str = "csv",
    ):
        """
        Export OCR results.
        """

        return self.exporter.export(
            dataframe=dataframe,
            output_path=output_path,
            file_format=file_format,
        )
        
    # =====================================================
    # Model Information
    # =====================================================

    def active_model(self) -> dict:
        """
        Return active model information.
        """

        return self.model_manager.model_summary()

    # =====================================================
    # Health
    # =====================================================

    def health(self) -> dict:
        """
        Return pipeline status.
        """

        model_status = (
            self.model_manager.status()
        )

        return {
            "detector_loaded": model_status.get(
                "detector_loaded",
                False,
            ),
            "ocr_loaded": model_status.get(
                "ocr_loaded",
                False,
            ),
            "model_loaded": model_status.get(
                "model_loaded",
                False,
            ),
            "active_model": model_status.get(
                "active_model",
            ),
            "active_version": model_status.get(
                "active_version",
            ),
            "ready": model_status.get(
                "ready",
                False,
            ),
        }

    # =====================================================
    # Reset
    # =====================================================

    def reset(
        self,
    ) -> None:
        """
        Reset the OCR pipeline.
        """

        self.model_manager.unload_all()

    # =====================================================
    # Status
    # =====================================================

    def status(
        self,
    ) -> dict:
        """
        Return pipeline status.
        """

        return {
            "pipeline": "OCR Pipeline",
            "health": self.health(),
            "model": self.active_model(),
        }


ocr_pipeline = OCRPipeline()
            