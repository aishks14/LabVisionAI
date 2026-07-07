"""
=========================================================
LabVisionAI

Inference Tests

Author  : Aishwarya Kumar Singh
Version : 1.0.0
=========================================================
"""

from pathlib import Path

import pandas as pd

from src.core.document.document_parser import document_parser
from src.core.document.document_analyzer import document_analyzer
from src.core.preprocessing import preprocessor
from src.core.detector import detector
from src.core.ocr_engine import ocr_engine
from src.core.pipeline.inference import ocr_pipeline


TEST_IMAGE = Path("uploads/images/sample.png")


def test_document_supported():
    """
    Verify supported document type.
    """

    assert document_parser.is_supported(TEST_IMAGE)


def test_document_parser():
    """
    Verify document parser.
    """

    pages = document_parser.parse(TEST_IMAGE)
    assert isinstance(pages, list)
    assert len(pages) >= 1


def test_document_analyzer():
    """
    Verify document analyzer.
    """

    analysis = document_analyzer.analyze(TEST_IMAGE)
    assert isinstance(analysis, dict)
    assert analysis["page_count"] >= 1


def test_preprocessor():
    """
    Verify preprocessing.
    """

    pages = document_parser.parse(TEST_IMAGE)
    image = preprocessor.preprocess(
        pages[0]
    )

    assert image is not None


def test_detector_loaded():
    """
    Verify detector loading.
    """

    detector.load()
    assert detector.loaded is True


def test_ocr_loaded():
    """
    Verify OCR loading.
    """

    ocr_engine.load()
    assert ocr_engine.loaded is True


def test_detector_prediction():
    """
    Verify object detection.
    """

    pages = document_parser.parse(TEST_IMAGE)
    detections = detector.detect(
        pages[0]
    )

    assert isinstance(
        detections,
        list,
    )


def test_ocr_prediction():
    """
    Verify OCR.
    """

    pages = document_parser.parse(TEST_IMAGE)
    result = ocr_engine.process(
        pages[0]
    )

    assert isinstance(
        result,
        dict,
    )


def test_pipeline():
    """
    Verify full OCR pipeline.
    """

    result = ocr_pipeline.process(
        TEST_IMAGE
    )

    assert isinstance(
        result,
        dict,
    )

    assert "table" in result


def test_dataframe():
    """
    Verify dataframe output.
    """

    result = ocr_pipeline.process(
        TEST_IMAGE
    )

    assert isinstance(
        result["table"],
        pd.DataFrame,
    )


def test_summary():
    """
    Verify summary generation.
    """

    result = ocr_pipeline.process(
        TEST_IMAGE
    )

    assert isinstance(
        result["summary"],
        dict,
    )


def test_validation():
    """
    Verify validation output.
    """

    result = ocr_pipeline.process(
        TEST_IMAGE
    )

    assert isinstance(
        result["validation_errors"],
        list,
    )


def test_pipeline_health():
    """
    Verify pipeline health.
    """

    health = ocr_pipeline.health()

    assert isinstance(
        health,
        dict,
    )

    assert "ready" in health


def test_export_csv(tmp_path):
    """
    Verify CSV export.
    """

    result = ocr_pipeline.process(
        TEST_IMAGE
    )

    output = (
        tmp_path / "result.csv"
    )

    exported = ocr_pipeline.export(
        dataframe=result["table"],
        output_path=output,
        file_format="csv",
    )

    assert exported.exists()


def test_export_excel(tmp_path):
    """
    Verify Excel export.
    """

    result = ocr_pipeline.process(
        TEST_IMAGE
    )

    output = (
        tmp_path / "result.xlsx"
    )

    exported = ocr_pipeline.export(
        dataframe=result["table"],
        output_path=output,
        file_format="excel",
    )

    assert exported.exists()


def test_export_json(tmp_path):
    """
    Verify JSON export.
    """

    result = ocr_pipeline.process(
        TEST_IMAGE
    )

    output = (
        tmp_path / "result.json"
    )

    exported = ocr_pipeline.export(
        dataframe=result["table"],
        output_path=output,
        file_format="json",
    )

    assert exported.exists()