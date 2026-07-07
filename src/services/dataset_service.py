"""
=========================================================
LabVisionAI
Dataset Service

Author  : Aishwarya Kumar Singh
Version : 2.0.0

Business logic for dataset management.
=========================================================
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from config import DATASETS_PATH
from src.database.repositories.dataset_repository import (
    dataset_repository,
)


class DatasetService:
    """Dataset Service"""

    def __init__(self):

        self.datasets_root = Path(DATASETS_PATH)

        self.datasets_root.mkdir(
            parents=True,
            exist_ok=True,
        )

    # =====================================================
    # Dashboard Statistics
    # =====================================================

    def get_statistics(self) -> dict[str, Any]:

        datasets = dataset_repository.get_all()

        image_count = 0
        annotation_count = 0

        for dataset in datasets:

            image_count += dataset.get(
                "image_count",
                dataset.get(
                    "image_count",
                    0,
                ),
            )

            annotation_count += dataset.get(
                "annotation_count",
                dataset.get(
                    "annotation_count",
                    0,
                ),
            )

        return {

            "datasets": len(datasets),

            "images": image_count,

            "annotations": annotation_count,

            "versions": len(
                set(
                    d.get(
                        "version",
                        "1.0.0",
                    )
                    for d in datasets
                )
            ),
        }

    # =====================================================
    # Create Dataset
    # =====================================================

    def create(
        self,
        name: str,
        description: str = "",
    ) -> int:

        dataset_folder = (
            self.datasets_root /
            name
        )

        dataset_folder.mkdir(
            parents=True,
            exist_ok=True,
        )

        (dataset_folder / "images").mkdir(
            exist_ok=True,
        )

        (dataset_folder / "labels").mkdir(
            exist_ok=True,
        )

        dataset_id = dataset_repository.create_dataset(
            name=name,
            version="1.0.0",
            description=description,
        )

        return dataset_id

    # =====================================================
    # Dataset List
    # =====================================================

    def get_all(self):

        return dataset_repository.get_all()

    def get_dataset_names(self):

        datasets = self.get_all()

        return [
            dataset["name"]
            for dataset in datasets
        ]

    def get_by_id(
        self,
        dataset_id: int,
    ):

        return dataset_repository.get_by_id(
            dataset_id
        )

    # =====================================================
    # Import Images
    # =====================================================

    def import_images(
        self,
        dataset_id: int,
        uploaded_files,
    ) -> int:

        dataset = dataset_repository.get_by_id(
            dataset_id
        )

        if dataset is None:

            raise ValueError(
                "Dataset not found."
            )

        images_dir = (
            self.datasets_root /
            dataset["name"] /
            "images"
        )

        images_dir.mkdir(
            parents=True,
            exist_ok=True,
        )

        imported = 0

        for uploaded_file in uploaded_files:

            destination = (
                images_dir /
                uploaded_file.name
            )

            with open(
                destination,
                "wb",
            ) as f:

                f.write(
                    uploaded_file.getbuffer()
                )

            dataset_repository.save_image(
                dataset_id=dataset_id,
                image_path=str(destination),
                split="train",
            )

            imported += 1

        return imported

    # =====================================================
    # Images
    # =====================================================

    def get_images(
        self,
        dataset_id: int,
    ):

        return dataset_repository.get_images(
            dataset_id
        )

    # =====================================================
    # Delete Dataset
    # =====================================================

    def delete(
        self,
        dataset_id: int,
    ) -> bool:

        dataset = dataset_repository.get_by_id(
            dataset_id
        )

        if dataset:

            folder = (
                self.datasets_root /
                dataset["name"]
            )

            if folder.exists():

                import shutil

                shutil.rmtree(
                    folder,
                    ignore_errors=True,
                )

        return dataset_repository.delete_dataset(
            dataset_id
        )

    # =====================================================
    # Export Dataset
    # =====================================================

    def export_dataset(
        self,
        dataset_id: int,
        export_path: str,
    ):

        return dataset_repository.export_dataset(
            dataset_id,
            export_path,
        )


dataset_service = DatasetService()