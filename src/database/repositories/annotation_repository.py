"""
=========================================================
LabVisionAI
Annotation Repository

Author  : Aishwarya Kumar Singh
Version : 2.0.0

Annotation Repository
=========================================================
"""

from __future__ import annotations

from src.database.database import db
from src.database.repositories.base_repository import BaseRepository


class AnnotationRepository(BaseRepository):
    """Repository for annotation operations."""

    table_name = "annotations"

    # =====================================================
    # Create Annotation
    # =====================================================

    def create(
        self,
        dataset_id: int,
        image_name: str,
        label: str,
        bbox_x: float,
        bbox_y: float,
        bbox_width: float,
        bbox_height: float,
        confidence: float = 1.0,
        notes: str = "",
    ):

        cursor = db.execute(
            """
            INSERT INTO annotations
            (
                dataset_id,
                image_name,
                label,
                confidence,
                bbox_x,
                bbox_y,
                bbox_width,
                bbox_height,
                notes
            )
            VALUES
            (
                ?,?,?,?,?,?,?,?,?
            )
            """,
            (
                dataset_id,
                image_name,
                label,
                confidence,
                bbox_x,
                bbox_y,
                bbox_width,
                bbox_height,
                notes,
            ),
        )

        return cursor.lastrowid

    # =====================================================
    # Get Annotation
    # =====================================================

    def get(
        self,
        annotation_id: int,
    ):

        return self.get_by_id(
            annotation_id
        )

    # =====================================================
    # Get By Dataset
    # =====================================================

    def get_by_dataset(
        self,
        dataset_id: int,
    ):

        return db.fetch_all(
            """
            SELECT *
            FROM annotations
            WHERE dataset_id=?
            ORDER BY id
            """,
            (
                dataset_id,
            ),
        )

    # =====================================================
    # Get By Image
    # =====================================================

    def get_by_image(
        self,
        image_name: str,
    ):

        return db.fetch_all(
            """
            SELECT *
            FROM annotations
            WHERE image_name=?
            ORDER BY id
            """,
            (
                image_name,
            ),
        )

    # =====================================================
    # Update Annotation
    # =====================================================

    def update(
        self,
        annotation_id: int,
        label: str,
        bbox_x: float,
        bbox_y: float,
        bbox_width: float,
        bbox_height: float,
        confidence: float = 1.0,
        notes: str = "",
    ):

        db.execute(
            """
            UPDATE annotations
            SET
                label=?,
                confidence=?,
                bbox_x=?,
                bbox_y=?,
                bbox_width=?,
                bbox_height=?,
                notes=?
            WHERE id=?
            """,
            (
                label,
                confidence,
                bbox_x,
                bbox_y,
                bbox_width,
                bbox_height,
                notes,
                annotation_id,
            ),
        )

        return True

    # =====================================================
    # Delete Annotation
    # =====================================================

    def delete_annotation(
        self,
        annotation_id: int,
    ):

        db.execute(
            """
            DELETE
            FROM annotations
            WHERE id=?
            """,
            (
                annotation_id,
            ),
        )

        return True

    # =====================================================
    # Delete Image Annotations
    # =====================================================

    def delete_image_annotations(
        self,
        image_name: str,
    ):

        db.execute(
            """
            DELETE FROM annotations
            WHERE image_name=?
            """,
            (
                image_name,
            ),
        )

        return True

    # =====================================================
    # Statistics
    # =====================================================

    def statistics(
        self,
        dataset_id: int,
    ):

        total = db.fetch_one(
            """
            SELECT COUNT(*) total
            FROM annotations
            WHERE dataset_id=?
            """,
            (
                dataset_id,
            ),
        )["total"]

        labels = db.fetch_all(
            """
            SELECT
                label,
                COUNT(*) total
            FROM annotations
            WHERE dataset_id=?
            GROUP BY label
            ORDER BY total DESC
            """,
            (
                dataset_id,
            ),
        )

        return {

            "annotations": total,

            "classes": labels,
        }

    # =====================================================
    # Export YOLO
    # =====================================================

    def export_yolo(
        self,
        image_name: str,
    ):

        annotations = self.get_by_image(
            image_name
        )

        lines = []

        for ann in annotations:

            lines.append(
                "{} {:.6f} {:.6f} {:.6f} {:.6f}".format(
                    0,
                    ann["bbox_x"],
                    ann["bbox_y"],
                    ann["bbox_width"],
                    ann["bbox_height"],
                )
            )

        return "\n".join(lines)


annotation_repository = AnnotationRepository()