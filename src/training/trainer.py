"""
=========================================================
LabVisionAI
Model Trainer

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Training pipeline for YOLO models.
=========================================================
"""

from __future__ import annotations

from datetime import datetime
from pathlib import Path
import numpy as np
from ultralytics import YOLO
import torch

from config import (
    TRAINED_MODELS_PATH,
    DATASETS_PATH,
)

from src.training.dataset_builder import dataset_builder
from src.training.augmentation import augmentation


class ModelTrainer:
    """YOLO model training manager."""

    def __init__(self) -> None:

        self.model = None
        self.last_training_results = None

    # =====================================================
    # Model
    # =====================================================

    def load_model(
        self,
        model_name: str = "yolov8n.pt",
    ) -> None:
        """
        Load a pretrained YOLO model.
        """

        self.model = YOLO(model_name)

    def load_weights(
        self,
        weights: str | Path,
    ) -> None:
        """
        Load custom trained weights.
        """

        self.model = YOLO(str(weights))

    # =====================================================
    # Dataset
    # =====================================================

    def prepare_dataset(
        self,
        image_directory: str | Path,
        label_directory: str | Path,
        class_names: list[str],
        version: str | None = None,
    ) -> Path:
        """
        Prepare dataset for training.
        """

        if version is None:

            version = datetime.now().strftime(
                "%Y%m%d_%H%M%S"
            )

        output_directory = (
            Path(DATASETS_PATH)
            / "versions"
            / version
        )

        result = dataset_builder.build(
            image_directory=image_directory,
            label_directory=label_directory,
            output_directory=output_directory,
            class_names=class_names,
        )

        if not result["success"]:

            raise RuntimeError(
                "\n".join(result["errors"])
            )

        return result["yaml"]

    # =====================================================
    # Augmentation
    # =====================================================

    def augment_dataset(
        self,
        image_directory: str | Path,
        label_directory: str | Path,
        output_directory: str | Path,
        copies_per_image: int = 3,
        train_split: float = 0.8,
        validation_split: float = 0.1,
        test_split: float = 0.1,
    ) -> dict:
        """
        Create an augmented dataset.
        """

        return augmentation.create_dataset(
            image_directory=image_directory,
            label_directory=label_directory,
            output_directory=output_directory,
            copies_per_image=copies_per_image,
            train_split=train_split,
            validation_split=validation_split,
            test_split=test_split,
        )

    def prepare_augmented_dataset(
        self,
        image_directory: str | Path,
        label_directory: str | Path,
        class_names: list[str],
        version: str | None = None,
        copies_per_image: int = 3,
    ) -> Path:
        """
        Augment images and automatically generate
        dataset.yaml.
        """

        if version is None:

            version = datetime.now().strftime(
                "%Y%m%d_%H%M%S"
            )

        output_directory = (
            Path(DATASETS_PATH)
            / "versions"
            / version
        )

        result = self.augment_dataset(
            image_directory=image_directory,
            label_directory=label_directory,
            output_directory=output_directory,
            copies_per_image=copies_per_image,
        )

        if not result.get(
            "success",
            False,
        ):

            raise RuntimeError(
                "\n".join(
                    result.get(
                        "errors",
                        [
                            "Dataset augmentation failed."
                        ],
                    )
                )
            )

        dataset = dataset_builder.build(
            image_directory=(
                output_directory / "images"
            ),
            label_directory=(
                output_directory / "labels"
            ),
            output_directory=output_directory,
            class_names=class_names,
        )

        if not dataset["success"]:

            raise RuntimeError(
                "\n".join(
                    dataset["errors"]
                )
            )

        return dataset["yaml"]

    # =====================================================
    # Training
    # =====================================================

    def train(
        self,
        data_yaml: str | Path | None = None,
        dataset_path: str | Path | None = None,
        epochs: int = 100,
        image_size: int = 640,
        imgsz: int | None = None,
        batch_size: int = 16,
        batch: int | None = None,
        device: str | None = None,
        workers: int = 8,
        cache: bool = False,
        optimizer: str = "auto",
        learning_rate: float = 0.01,
        patience: int = 50,
        save: bool = True,
        plots: bool = True,
        verbose: bool = True,
        resume: bool = False,
        pretrained: bool = True,
        project: str | Path = TRAINED_MODELS_PATH,
        experiment_name: str = "training",
        name: str | None = None,
        **kwargs,
    ) -> dict:
        """
        Train YOLO model.

        Supports both the new and legacy APIs.
        """
        
        if self.model is None:
            self.load_model()

        # ---------------------------------------
        # Backward compatibility
        # ---------------------------------------

        if data_yaml is None:
            data_yaml = dataset_path

        if data_yaml is None:
            raise ValueError(
                "Dataset path is required."
            )

        if imgsz is not None:
            image_size = imgsz

        if batch is not None:
            batch_size = batch

        if name:
            experiment_name = name

        # -------------------------------------------------
        # Automatically select training device
        # -------------------------------------------------

        if device is None or device == "auto":
            if torch.cuda.is_available():
                device = "0"
                print("Training on GPU")
            else:
                device = "cpu"
                print("Training on CPU")

        results = self.model.train(
            data=str(data_yaml),
            epochs=epochs,
            imgsz=image_size,
            batch=batch_size,
            device=device,
            workers=workers,
            cache=cache,
            optimizer=optimizer,
            lr0=learning_rate,
            patience=patience,
            pretrained=pretrained,
            resume=resume,
            save=save,
            plots=plots,
            verbose=verbose,
            project=str(project),
            name=experiment_name,
            exist_ok=True,
            **kwargs,
        )

        self.last_training_results = results

        return {
            "status": "completed",
            "results": results,
            "model_directory": str(
                Path(project)
                / experiment_name
            ),
            "weights": {
                "best": str(
                    Path(project)
                    / experiment_name
                    / "weights"
                    / "best.pt"
                ),
                "last": str(
                    Path(project)
                    / experiment_name
                    / "weights"
                    / "last.pt"
                ),
            },
        }

    # =====================================================
    # Validation
    # =====================================================

    def validate(
        self,
        data_yaml: str | Path,
    ) -> dict:
        """
        Validate trained model.
        """

        if self.model is None:

            raise RuntimeError(
                "No model loaded."
            )

        metrics = self.model.val(
            data=str(data_yaml)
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
    # Prediction
    # =====================================================

    def predict(
        self,
        source: str | Path,
        confidence: float = 0.25,
        save: bool = False,
        **kwargs,
    ):
        """
        Run inference using the loaded model.
        """

        if self.model is None:

            raise RuntimeError(
                "No model loaded."
            )

        return self.model.predict(
            source=str(source),
            conf=confidence,
            save=save,
            **kwargs,
        )

    # =====================================================
    # Benchmark
    # =====================================================

    def benchmark(
        self,
        image: str | Path,
    ) -> dict:
        """
        Measure inference speed.
        """

        if self.model is None:

            raise RuntimeError(
                "No model loaded."
            )

        results = self.model.predict(
            source=str(image),
            verbose=False,
        )

        speed = {}

        if results:

            speed = getattr(
                results[0],
                "speed",
                {},
            )

        return {
            "preprocess_ms": speed.get(
                "preprocess",
                0,
            ),
            "inference_ms": speed.get(
                "inference",
                0,
            ),
            "postprocess_ms": speed.get(
                "postprocess",
                0,
            ),
            "total_ms": sum(
                speed.values()
            )
            if speed
            else 0,
        }

    # =====================================================
    # Export
    # =====================================================

    def export(
        self,
        format: str = "onnx",
    ) -> str:
        """
        Export trained model.
        """

        if self.model is None:

            raise RuntimeError(
                "No model loaded."
            )

        return self.model.export(
            format=format
        )

    # =====================================================
    # Utilities
    # =====================================================

    def get_best_weights(
        self,
        experiment_name: str,
        project: str | Path = TRAINED_MODELS_PATH,
    ) -> Path:
        """
        Return best.pt path.
        """

        return (
            Path(project)
            / experiment_name
            / "weights"
            / "best.pt"
        )

    def get_last_weights(
        self,
        experiment_name: str,
        project: str | Path = TRAINED_MODELS_PATH,
    ) -> Path:
        """
        Return last.pt path.
        """

        return (
            Path(project)
            / experiment_name
            / "weights"
            / "last.pt"
        )
        
    def summary(self) -> dict:
        """
        Return trainer information.
        """

        model_name = None

        if self.model is not None:

            model_name = getattr(
                self.model,
                "ckpt_path",
                None,
            )

            if model_name is not None:
                model_name = str(model_name)

        return {
            "model_loaded": self.model is not None,
            "model": model_name,
            "training_completed": (
                self.last_training_results
                is not None
            ),
        }

    def reset(self) -> None:
        """
        Reset trainer state.
        """

        self.model = None
        self.last_training_results = None


trainer = ModelTrainer()