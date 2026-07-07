"""
=========================================================
LabVisionAI
Training Validator

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Dataset and trained model validation.
=========================================================
"""

from __future__ import annotations

from pathlib import Path

from ultralytics import YOLO


class TrainingValidator:
    """Validate datasets and trained models."""

    IMAGE_EXTENSIONS = {
        ".jpg",
        ".jpeg",
        ".png",
        ".bmp",
        ".tif",
        ".tiff",
    }

    # =====================================================
    # Dataset Validation
    # =====================================================

    def validate_dataset(
        self,
        image_directory: str | Path,
        label_directory: str | Path,
    ) -> dict:
        """
        Validate image/label dataset.
        """

        image_directory = Path(image_directory)
        label_directory = Path(label_directory)

        images = []
        labels = []

        for extension in self.IMAGE_EXTENSIONS:
            images.extend(
                image_directory.glob(f"*{extension}")
            )

        labels.extend(
            label_directory.glob("*.txt")
        )

        missing_labels = []
        orphan_labels = []

        image_names = {
            image.stem
            for image in images
        }

        label_names = {
            label.stem
            for label in labels
        }

        for image in images:

            if image.stem not in label_names:

                missing_labels.append(
                    image.name
                )

        for label in labels:

            if label.stem not in image_names:

                orphan_labels.append(
                    label.name
                )

        return {
            "valid": (
                len(missing_labels) == 0
                and len(orphan_labels) == 0
            ),
            "image_count": len(images),
            "total_labels": len(labels),
            "missing_labels": missing_labels,
            "orphan_labels": orphan_labels,
        }

    # =====================================================
    # Annotation Validation
    # =====================================================

    def validate_annotation(
        self,
        label_file: str | Path,
    ) -> list[str]:
        """
        Validate YOLO annotation file.
        """

        label_file = Path(label_file)

        errors = []

        if not label_file.exists():

            errors.append(
                "Annotation file does not exist."
            )

            return errors

        with open(
            label_file,
            "r",
            encoding="utf-8",
        ) as file:

            for line_number, line in enumerate(
                file,
                start=1,
            ):

                values = line.strip().split()

                if len(values) != 5:

                    errors.append(
                        f"Line {line_number}: "
                        "Invalid YOLO format."
                    )

                    continue

                try:

                    class_id = int(values[0])

                    if class_id < 0:

                        errors.append(
                            f"Line {line_number}: "
                            "Invalid class id."
                        )

                    coordinates = list(
                        map(float, values[1:])
                    )

                    for value in coordinates:

                        if value < 0 or value > 1:

                            errors.append(
                                f"Line {line_number}: "
                                "Coordinates must "
                                "be between 0 and 1."
                            )

                except ValueError:

                    errors.append(
                        f"Line {line_number}: "
                        "Invalid numeric values."
                    )

        return errors

    # =====================================================
    # Model Validation
    # =====================================================

    def validate_model(
        self,
        model_path: str | Path,
        data_yaml: str | Path,
    ) -> dict:
        """
        Evaluate a trained YOLO model.
        """

        model = YOLO(str(model_path))

        metrics = model.val(
            data=str(data_yaml),
        )

        return {
            "precision": getattr(
                metrics.box,
                "mp",
                0.0,
            ),
            "recall": getattr(
                metrics.box,
                "mr",
                0.0,
            ),
            "mAP50": getattr(
                metrics.box,
                "map50",
                0.0,
            ),
            "mAP50_95": getattr(
                metrics.box,
                "map",
                0.0,
            ),
        }

    # =====================================================
    # Deployment Readiness
    # =====================================================

    def deployment_ready(
        self,
        metrics: dict,
        minimum_map: float = 0.75,
    ) -> bool:
        """
        Check whether a model is ready
        for deployment.
        """

        return (
            metrics.get(
                "mAP50",
                0.0,
            )
            >= minimum_map
        )

    # =====================================================
    # Summary
    # =====================================================

    def summary(
        self,
        dataset_result: dict,
        metrics: dict | None = None,
    ) -> dict:
        """
        Return validation summary.
        """

        summary = {
            "dataset_valid": dataset_result[
                "valid"
            ],
            "images": dataset_result[
                "image_count"
            ],
            "labels": dataset_result[
                "total_labels"
            ],
        }

        if metrics:

            summary.update(
                {
                    "precision": metrics.get(
                        "precision"
                    ),
                    "recall": metrics.get(
                        "recall"
                    ),
                    "mAP50": metrics.get(
                        "mAP50"
                    ),
                    "deployment_ready": (
                        self.deployment_ready(
                            metrics
                        )
                    ),
                }
            )

        return summary


training_validator = TrainingValidator()