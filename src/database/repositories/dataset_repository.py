"""
=========================================================
LabVisionAI
Dataset Repository

Author  : Aishwarya Kumar Singh
Version : 2.0.0

Dataset Repository
=========================================================
"""

from __future__ import annotations

import shutil
from pathlib import Path

from src.database.database import db
from src.database.repositories.base_repository import BaseRepository


class DatasetRepository(BaseRepository):
    """Dataset Repository"""

    table_name = "datasets"

    # =====================================================
    # Create Dataset
    # =====================================================

    def create_dataset(
        self,
        name: str,
        version: str = "1.0.0",
        description: str = "",
    ) -> int:

        existing = db.fetch_one(
            """
            SELECT id
            FROM datasets
            WHERE name=?
            """,
            (name,),
        )

        if existing:

            return existing["id"]

        return db.execute(
            """
            INSERT INTO datasets
            (
                name,
                version,
                description,
                status
            )
            VALUES
            (
                ?,?,?,?
            )
            """,
            (
                name,
                version,
                description,
                "Active",
            ),
        )

    # =====================================================
    # Get Dataset
    # =====================================================

    def get_by_id(
        self,
        dataset_id: int,
    ):

        return db.fetch_one(
            """
            SELECT *
            FROM datasets
            WHERE id=?
            """,
            (dataset_id,),
        )

    def get_by_name(
        self,
        name: str,
    ):

        return db.fetch_one(
            """
            SELECT *
            FROM datasets
            WHERE name=?
            """,
            (name,),
        )

    # =====================================================
    # Get All
    # =====================================================

    def get_all(self):

        datasets = db.fetch_all(
            """
            SELECT *
            FROM datasets
            ORDER BY created_at DESC
            """
        )

        for dataset in datasets:

            image_count = db.fetch_one(
                """
                SELECT COUNT(*) AS total
                FROM dataset_images
                WHERE dataset_id=?
                """,
                (
                    dataset["id"],
                ),
            )

            dataset["image_count"] = (
                image_count["total"]
                if image_count
                else 0
            )

            annotation_count = db.fetch_one(
                """
                SELECT COUNT(*) AS total
                FROM annotations
                WHERE dataset_id=?
                """,
                (
                    dataset["id"],
                ),
            )

            dataset["annotation_count"] = (
                annotation_count["total"]
                if annotation_count
                else 0
            )

        return datasets

    # =====================================================
    # Images
    # =====================================================

    def save_image(
        self,
        dataset_id: int,
        image_path: str,
        split: str = "train",
    ):

        filename = Path(image_path).name

        image = db.fetch_one(
            """
            SELECT id
            FROM dataset_images
            WHERE
                dataset_id=?
                AND filename=?
            """,
            (
                dataset_id,
                filename,
            ),
        )

        if image:

            return image["id"]

        image_id = db.execute(
            """
            INSERT INTO dataset_images
            (
                dataset_id,
                filename,
                image_path,
                split
            )
            VALUES
            (
                ?,?,?,?
            )
            """,
            (
                dataset_id,
                filename,
                image_path,
                split,
            ),
        )

        self.update_image_count(
            dataset_id
        )

        return image_id

    def get_images(
        self,
        dataset_id: int,
    ):

        return db.fetch_all(
            """
            SELECT
                id,
                filename,
                image_path,
                split,
                created_at
            FROM dataset_images
            WHERE dataset_id=?
            ORDER BY filename
            """,
            (
                dataset_id,
            ),
        )

    def delete_image(
        self,
        image_id: int,
    ):

        image = db.fetch_one(
            """
            SELECT *
            FROM dataset_images
            WHERE id=?
            """,
            (
                image_id,
            ),
        )

        if image:

            path = Path(
                image["image_path"]
            )

            if path.exists():

                path.unlink()

            db.execute(
                """
                DELETE
                FROM dataset_images
                WHERE id=?
                """,
                (
                    image_id,
                ),
            )

            self.update_image_count(
                image["dataset_id"]
            )

        return True

    # =====================================================
    # Dataset Statistics
    # =====================================================

    def update_image_count(
        self,
        dataset_id: int,
    ):

        total = db.fetch_one(
            """
            SELECT COUNT(*) AS total
            FROM dataset_images
            WHERE dataset_id=?
            """,
            (
                dataset_id,
            ),
        )

        db.execute(
            """
            UPDATE datasets
            SET image_count=?
            WHERE id=?
            """,
            (
                total["total"],
                dataset_id,
            ),
        )

    def get_statistics(self):

        datasets = db.fetch_one(
            """
            SELECT COUNT(*) AS total
            FROM datasets
            """
        )

        images = db.fetch_one(
            """
            SELECT COUNT(*) AS total
            FROM dataset_images
            """
        )

        annotations = db.fetch_one(
            """
            SELECT COUNT(*) AS total
            FROM annotations
            """
        )

        return {

            "datasets": datasets["total"],

            "images": images["total"],

            "annotations": annotations["total"],

            "versions": db.fetch_one(
                """
                SELECT COUNT(DISTINCT version)
                AS total
                FROM datasets
                """
            )["total"],
        }

    # =====================================================
    # Delete Dataset
    # =====================================================

    def delete_dataset(
        self,
        dataset_id: int,
    ):

        dataset = self.get_by_id(
            dataset_id
        )

        if dataset:

            if dataset.get(
                "dataset_path"
            ):

                folder = Path(
                    dataset["dataset_path"]
                )

                if folder.exists():

                    shutil.rmtree(
                        folder,
                        ignore_errors=True,
                    )

        db.execute(
            """
            DELETE
            FROM dataset_images
            WHERE dataset_id=?
            """,
            (
                dataset_id,
            ),
        )

        db.execute(
            """
            DELETE
            FROM datasets
            WHERE id=?
            """,
            (
                dataset_id,
            ),
        )

        return True

    # =====================================================
    # Export
    # =====================================================

    def export_dataset(
        self,
        dataset_id: int,
        export_path: str,
    ):

        dataset = self.get_by_id(
            dataset_id
        )

        if dataset is None:

            return False

        source = Path(
            dataset["dataset_path"]
        )

        destination = Path(
            export_path
        )

        shutil.make_archive(
            str(destination),
            "zip",
            source,
        )

        return True


dataset_repository = DatasetRepository()