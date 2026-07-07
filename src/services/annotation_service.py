"""
=========================================================
LabVisionAI
Annotation Service

Author  : Aishwarya Kumar Singh
Version : 2.0.0

Business logic for annotation management.
=========================================================
"""

from __future__ import annotations

from pathlib import Path

from src.database.repositories.annotation_repository import (
    annotation_repository,
)
from src.database.repositories.dataset_repository import (
    dataset_repository,
)


class AnnotationService:
    """Annotation Service"""

    # =====================================================
    # Dataset Images
    # =====================================================

    def get_dataset_images(
        self,
        dataset_id: int,
    ):

        return dataset_repository.get_images(
            dataset_id
        )

    # =====================================================
    # Image Annotations
    # =====================================================

    def get_annotations(
        self,
        image_name: str,
    ):

        return annotation_repository.get_by_image(
            image_name
        )

    # =====================================================
    # Add Annotation
    # =====================================================

    def add_annotation(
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

        return annotation_repository.create(
            dataset_id=dataset_id,
            image_name=image_name,
            label=label,
            bbox_x=bbox_x,
            bbox_y=bbox_y,
            bbox_width=bbox_width,
            bbox_height=bbox_height,
            confidence=confidence,
            notes=notes,
        )

    # =====================================================
    # Update Annotation
    # =====================================================

    def update_annotation(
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

        return annotation_repository.update(
            annotation_id=annotation_id,
            label=label,
            bbox_x=bbox_x,
            bbox_y=bbox_y,
            bbox_width=bbox_width,
            bbox_height=bbox_height,
            confidence=confidence,
            notes=notes,
        )

    # =====================================================
    # Delete Annotation
    # =====================================================

    def delete_annotation(
        self,
        annotation_id: int,
    ):

        return annotation_repository.delete_annotation(
            annotation_id
        )

    # =====================================================
    # YOLO Export
    # =====================================================

    def export_yolo_labels(
        self,
        image_name: str,
    ):

        annotations = annotation_repository.get_by_image(
            image_name
        )

        if not annotations:
            return None

        for dataset in dataset_repository.get_all():

            images = dataset_repository.get_images(
                dataset["id"]
            )

            for image in images:

                if image["filename"] == image_name:

                    label_path = (
                        Path(image["image_path"]).parent.parent
                        / "labels"
                        / (Path(image["filename"]).stem + ".txt")
                    )

                    label_path.parent.mkdir(
                        parents=True,
                        exist_ok=True,
                    )

                    label_path.write_text(
                        annotation_repository.export_yolo(
                            image_name
                        ),
                        encoding="utf-8",
                    )

                    return str(label_path)

        return None

    # =====================================================
    # Dataset Statistics
    # =====================================================

    def statistics(
        self,
        dataset_id: int,
    ):

        return annotation_repository.statistics(
            dataset_id
        )

    # =====================================================
    # Validate Dataset
    # =====================================================

    def validate_dataset(
        self,
        dataset_id: int,
    ):

        images = dataset_repository.get_images(
            dataset_id
        )

        missing = []

        for image in images:
            annotations = (
                annotation_repository.get_by_image(
                    image["filename"]
                )
            )

            if len(annotations) == 0:

                missing.append(
                    image["filename"]
                )

        return {

            "valid": len(missing) == 0,

            "missing_annotations": missing,
        }

    # =====================================================
    # Classes
    # =====================================================

    def get_classes(
        self,
        dataset_id: int,
    ):

        stats = annotation_repository.statistics(
            dataset_id
        )

        return [

            row["label"]

            for row in stats["classes"]

        ]


annotation_service = AnnotationService()