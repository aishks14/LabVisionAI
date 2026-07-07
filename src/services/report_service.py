"""
=========================================================
LabVisionAI
Report Service

Author  : Aishwarya Kumar Singh
Version : 2.0.0

Business logic for OCR reports.
=========================================================
"""

from __future__ import annotations

from datetime import datetime
from pathlib import Path
from uuid import uuid4

import pandas as pd

from src.database.repositories.report_repository import (
    report_repository,
)


class ReportService:
    """Business logic for reports."""

    # =====================================================
    # Create Report
    # =====================================================

    def create_report(
        self,
        file_name: str,
        file_path: str,
        analysis: dict,
        extracted_data,
        summary: dict,
    ) -> str:
        """
        Save OCR report.
        """

        report_id = (
            datetime.now().strftime("%Y%m%d")
            + "-"
            + uuid4().hex[:8].upper()
        )

        patient_name = (
            summary.get("patient_name")
            or analysis.get("patient_name")
            or "Unknown"
        )

        report_type = (
            analysis.get(
                "document_type",
                "Lab Report",
            )
        )

        accuracy = float(
            analysis.get(
                "ocr_score",
                0.0,
            )
        )

        processing_time = float(
            summary.get(
                "processing_time",
                0.0,
            )
        )

        report_repository.create_report(
            report_id=report_id,
            patient_name=patient_name,
            report_type=report_type,
            file_name=file_name,
            file_path=file_path,
            status="Completed",
            accuracy=accuracy,
            processing_time=processing_time,
        )

        #
        # Save OCR fields
        #

        if isinstance(extracted_data, pd.DataFrame):

            for _, row in extracted_data.iterrows():

                report_repository.add_result(
                    report_id=report_id,
                    field_name=str(
                        row.get(
                            "Label",
                            "",
                        )
                    ),
                    field_value=str(
                        row.get(
                            "Value",
                            "",
                        )
                    ),
                    confidence=float(
                        row.get(
                            "Confidence",
                            0,
                        )
                    ),
                )

        return report_id

    # =====================================================
    # Reports
    # =====================================================

    def get_all_reports(
        self,
        search: str = "",
        status: str = "All",
    ):
        """
        Return reports.
        """

        if search:

            reports = (
                report_repository.search(
                    search
                )
            )

        else:

            reports = (
                report_repository.get_all()
            )

        if status != "All":

            reports = [
                report
                for report in reports
                if report["status"] == status
            ]

        dataframe = []

        for report in reports:

            dataframe.append(
                {
                    "Report ID":
                        report["report_id"],

                    "Patient":
                        report["patient_name"],

                    "Type":
                        report["report_type"],

                    "Status":
                        report["status"],

                    "Accuracy":
                        report["accuracy"],

                    "Created":
                        report["created_at"],
                }
            )

        return dataframe

    # =====================================================
    # One Report
    # =====================================================

    def get_report(
        self,
        report_id: str,
    ):

        return report_repository.get_by_report_id(
            report_id
        )

    # =====================================================
    # Summary
    # =====================================================

    def get_summary(
        self,
        report_id: str,
    ):

        report = self.get_report(
            report_id
        )

        if report is None:

            return {}

        results = (
            report_repository.get_results(
                report_id
            )
        )

        return {
            "Patient":
                report["patient_name"],

            "Fields Extracted":
                len(results),

            "Accuracy":
                report["accuracy"],

            "Status":
                report["status"],
        }

    # =====================================================
    # Validation
    # =====================================================

    def validate_report(
        self,
        report_id: str,
    ):

        report = self.get_report(
            report_id
        )

        if report is None:

            return {
                "valid": False,
                "errors": [
                    "Report not found."
                ],
            }

        return {
            "valid": True,
            "errors": [],
        }

    # =====================================================
    # Export
    # =====================================================

    def export_report(
        self,
        report_id: str,
        export_format: str = "csv",
    ):

        results = (
            report_repository.get_results(
                report_id
            )
        )

        dataframe = pd.DataFrame(
            results
        )

        export_directory = Path(
            "exports"
        )

        export_directory.mkdir(
            exist_ok=True
        )

        output = (
            export_directory
            / f"{report_id}.{export_format}"
        )

        if export_format == "csv":

            dataframe.to_csv(
                output,
                index=False,
            )

        elif export_format == "json":

            dataframe.to_json(
                output,
                orient="records",
                indent=2,
            )

        elif export_format == "excel":

            dataframe.to_excel(
                output,
                index=False,
            )

        else:

            dataframe.to_csv(
                output,
                index=False,
            )

        return str(output)

    # =====================================================
    # Preview
    # =====================================================

    def preview_report(
        self,
        report_id: str,
    ):

        report = self.get_report(
            report_id
        )

        if report is None:

            raise ValueError(
                "Report not found."
            )

        return report

    # =====================================================
    # Delete
    # =====================================================

    def delete_report(
        self,
        report_id: str,
    ):

        return report_repository.delete(
            report_id
        )

    # =====================================================
    # Recent
    # =====================================================

    def get_recent_reports(
        self,
        limit: int = 10,
    ):

        return (
            report_repository.get_recent_reports(
                limit
            )
        )

    # =====================================================
    # Statistics
    # =====================================================

    def get_statistics(
        self,
    ):

        return (
            report_repository.get_statistics()
        )

    # =====================================================
    # Storage
    # =====================================================

    def storage_summary(
        self,
    ):

        return (
            report_repository.storage_summary()
        )


report_service = ReportService()