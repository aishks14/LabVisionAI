"""
=========================================================
LabVisionAI
Report Repository

Author  : Aishwarya Kumar Singh
Version : 2.0.0

Repository for OCR Reports.
=========================================================
"""

from __future__ import annotations

from src.database.database import db
from src.database.repositories.base_repository import (
    BaseRepository,
)


class ReportRepository(BaseRepository):
    """Repository for OCR reports."""

    table_name = "reports"

    # =====================================================
    # Create Report
    # =====================================================

    def create_report(
        self,
        report_id: str,
        patient_name: str,
        report_type: str,
        file_name: str,
        file_path: str,
        status: str,
        accuracy: float,
        processing_time: float,
    ) -> int:
        """
        Insert report.
        """

        db.execute(
            """
            INSERT INTO reports
            (
                report_id,
                patient_name,
                report_type,
                file_name,
                file_path,
                status,
                accuracy,
                processing_time
            )
            VALUES
            (
                ?,?,?,?,?,?,?,?
            )
            """,
            (
                report_id,
                patient_name,
                report_type,
                file_name,
                file_path,
                status,
                accuracy,
                processing_time,
            ),
        )

        report = db.fetch_one(
            """
            SELECT id
            FROM reports
            WHERE report_id=?
            """,
            (
                report_id,
            ),
        )

        return report["id"]

    # =====================================================
    # Save OCR Results
    # =====================================================

    def add_result(
        self,
        report_id: str,
        field_name: str,
        field_value: str,
        confidence: float,
    ) -> None:
        """
        Save extracted OCR field.
        """

        db.execute(
            """
            INSERT INTO report_results
            (
                report_id,
                field_name,
                field_value,
                confidence
            )
            VALUES
            (
                ?,?,?,?
            )
            """,
            (
                report_id,
                field_name,
                field_value,
                confidence,
            ),
        )

    # =====================================================
    # Get Reports
    # =====================================================

    def get_all(
        self,
    ) -> list[dict]:
        """
        Return every report.
        """

        return db.fetch_all(
            """
            SELECT *
            FROM reports
            ORDER BY created_at DESC
            """
        )

    def get_by_report_id(
        self,
        report_id: str,
    ) -> dict | None:
        """
        Return one report.
        """

        return db.fetch_one(
            """
            SELECT *
            FROM reports
            WHERE report_id=?
            """,
            (
                report_id,
            ),
        )

    def get_results(
        self,
        report_id: str,
    ) -> list[dict]:
        """
        Return OCR fields.
        """

        return db.fetch_all(
            """
            SELECT *
            FROM report_results
            WHERE report_id=?
            ORDER BY id
            """,
            (
                report_id,
            ),
        )

    # =====================================================
    # Search
    # =====================================================

    def search(
        self,
        keyword: str,
    ) -> list[dict]:
        """
        Search reports.
        """

        keyword = f"%{keyword}%"

        return db.fetch_all(
            """
            SELECT *
            FROM reports
            WHERE
                report_id LIKE ?
                OR patient_name LIKE ?
                OR file_name LIKE ?
            ORDER BY created_at DESC
            """,
            (
                keyword,
                keyword,
                keyword,
            ),
        )

    # =====================================================
    # Recent Reports
    # =====================================================

    def get_recent_reports(
        self,
        limit: int = 10,
    ) -> list[dict]:
        """
        Recent reports.
        """

        return db.fetch_all(
            """
            SELECT *
            FROM reports
            ORDER BY created_at DESC
            LIMIT ?
            """,
            (
                limit,
            ),
        )

    # =====================================================
    # Statistics
    # =====================================================

    def get_statistics(
        self,
    ) -> dict:
        """
        Dashboard statistics.
        """

        total = db.fetch_one(
            """
            SELECT COUNT(*) total
            FROM reports
            """
        )

        today = db.fetch_one(
            """
            SELECT COUNT(*) total
            FROM reports
            WHERE DATE(created_at)=DATE('now')
            """
        )

        success = db.fetch_one(
            """
            SELECT COUNT(*) total
            FROM reports
            WHERE status='Completed'
            """
        )

        failed = db.fetch_one(
            """
            SELECT COUNT(*) total
            FROM reports
            WHERE status='Failed'
            """
        )

        return {
            "total_reports":
                total["total"] if total else 0,

            "today_reports":
                today["total"] if today else 0,

            "successful_reports":
                success["total"] if success else 0,

            "failed_reports":
                failed["total"] if failed else 0,
        }

    # =====================================================
    # Delete
    # =====================================================

    def delete(
        self,
        report_id: str,
    ) -> bool:
        """
        Delete report.
        """

        db.execute(
            """
            DELETE
            FROM report_results
            WHERE report_id=?
            """,
            (
                report_id,
            ),
        )

        db.execute(
            """
            DELETE
            FROM reports
            WHERE report_id=?
            """,
            (
                report_id,
            ),
        )

        return True

    # =====================================================
    # Storage
    # =====================================================

    def storage_summary(
        self,
    ) -> dict:
        """
        Storage summary.
        """

        reports = db.fetch_one(
            """
            SELECT COUNT(*) total
            FROM reports
            """
        )

        results = db.fetch_one(
            """
            SELECT COUNT(*) total
            FROM report_results
            """
        )

        return {
            "Reports":
                reports["total"],

            "Extracted Fields":
                results["total"],
        }


report_repository = ReportRepository()