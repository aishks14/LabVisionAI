"""
=========================================================
LabVisionAI
File Manager

Author  : Aishwarya Kumar Singh
Version : 2.0.0

Centralized file management utilities.
=========================================================
"""

from __future__ import annotations

import shutil
from pathlib import Path

from config import DATASETS_PATH


class FileManager:

    def __init__(self):

        self.datasets_root = Path(DATASETS_PATH)

        self.datasets_root.mkdir(
            parents=True,
            exist_ok=True,
        )

    # =====================================================
    # Dataset Folder
    # =====================================================

    def dataset_folder(
        self,
        dataset_name: str,
    ) -> Path:

        folder = self.datasets_root / dataset_name

        folder.mkdir(
            parents=True,
            exist_ok=True,
        )

        return folder

    # =====================================================
    # Images Folder
    # =====================================================

    def images_folder(
        self,
        dataset_name: str,
    ) -> Path:

        folder = (
            self.dataset_folder(
                dataset_name
            )
            / "images"
        )

        folder.mkdir(
            parents=True,
            exist_ok=True,
        )

        return folder

    # =====================================================
    # Labels Folder
    # =====================================================

    def labels_folder(
        self,
        dataset_name: str,
    ) -> Path:

        folder = (
            self.dataset_folder(
                dataset_name
            )
            / "labels"
        )

        folder.mkdir(
            parents=True,
            exist_ok=True,
        )

        return folder

    # =====================================================
    # Save Uploaded Image
    # =====================================================

    def save_uploaded_image(
        self,
        dataset_name: str,
        uploaded_file,
    ) -> str:

        destination = (
            self.images_folder(
                dataset_name
            )
            / uploaded_file.name
        )

        with open(
            destination,
            "wb",
        ) as file:

            file.write(
                uploaded_file.getbuffer()
            )

        return str(destination)

    # =====================================================
    # Delete Image
    # =====================================================

    def delete_image(
        self,
        image_path: str,
    ) -> bool:

        path = Path(image_path)

        if path.exists():

            path.unlink()

            return True

        return False

    # =====================================================
    # Delete Dataset
    # =====================================================

    def delete_dataset(
        self,
        dataset_name: str,
    ):

        folder = (
            self.datasets_root
            / dataset_name
        )

        if folder.exists():

            shutil.rmtree(
                folder,
                ignore_errors=True,
            )

    # =====================================================
    # Export Dataset
    # =====================================================

    def export_dataset(
        self,
        dataset_name: str,
        output_zip: str,
    ):

        dataset_folder = (
            self.datasets_root
            / dataset_name
        )

        shutil.make_archive(
            output_zip.replace(".zip", ""),
            "zip",
            dataset_folder,
        )

        return output_zip

    # =====================================================
    # Check Image Exists
    # =====================================================

    def image_exists(
        self,
        dataset_name: str,
        filename: str,
    ) -> bool:

        return (
            self.images_folder(
                dataset_name
            )
            / filename
        ).exists()

    # =====================================================
    # List Images
    # =====================================================

    def list_images(
        self,
        dataset_name: str,
    ):

        folder = self.images_folder(
            dataset_name
        )

        return sorted(
            [
                file
                for file in folder.iterdir()
                if file.is_file()
            ]
        )


file_manager = FileManager()