"""
=========================================================
LabVisionAI
Dataset Builder

Author  : Aishwarya Kumar Singh
Version : 2.0.0

Builds YOLO dataset from imported images
and annotations.
=========================================================
"""

from __future__ import annotations

import random
import shutil
from pathlib import Path

import yaml


class DatasetBuilder:

    def build(
        self,
        image_directory: str | Path,
        label_directory: str | Path,
        output_directory: str | Path,
        class_names: list[str],
        train_ratio: float = 0.8,
        val_ratio: float = 0.1,
    ) -> dict:

        image_directory = Path(image_directory)
        label_directory = Path(label_directory)
        output_directory = Path(output_directory)

        train_images = output_directory / "images" / "train"
        val_images = output_directory / "images" / "val"
        test_images = output_directory / "images" / "test"

        train_labels = output_directory / "labels" / "train"
        val_labels = output_directory / "labels" / "val"
        test_labels = output_directory / "labels" / "test"

        for folder in (
            train_images,
            val_images,
            test_images,
            train_labels,
            val_labels,
            test_labels,
        ):
            folder.mkdir(parents=True, exist_ok=True)

        images = []

        for ext in (
            "*.jpg",
            "*.jpeg",
            "*.png",
            "*.bmp",
            "*.tif",
            "*.tiff",
        ):
            images.extend(image_directory.glob(ext))

        random.shuffle(images)

        total = len(images)

        train_end = int(total * train_ratio)
        val_end = train_end + int(total * val_ratio)

        train_set = images[:train_end]
        val_set = images[train_end:val_end]
        test_set = images[val_end:]

        self._copy(train_set, train_images, train_labels, label_directory)
        self._copy(val_set, val_images, val_labels, label_directory)
        self._copy(test_set, test_images, test_labels, label_directory)

        yaml_file = output_directory / "data.yaml"

        data = {
            "path": str(output_directory.resolve()),
            "train": "images/train",
            "val": "images/val",
            "test": "images/test",
            "names": {
                i: name
                for i, name in enumerate(class_names)
            },
        }

        with open(yaml_file, "w", encoding="utf-8") as fp:
            yaml.dump(
                data,
                fp,
                sort_keys=False,
            )

        return {
            "success": True,
            "yaml": yaml_file,
            "train_images": len(train_set),
            "val_images": len(val_set),
            "test_images": len(test_set),
            "errors": [],
        }

    def _copy(
        self,
        images,
        image_destination: Path,
        label_destination: Path,
        label_directory: Path,
    ):

        for image in images:

            shutil.copy2(
                image,
                image_destination / image.name,
            )

            label = (
                label_directory /
                f"{image.stem}.txt"
            )

            if label.exists():

                shutil.copy2(
                    label,
                    label_destination / label.name,
                )


dataset_builder = DatasetBuilder()