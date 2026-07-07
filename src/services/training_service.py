"""
=========================================================
LabVisionAI
Training Service

Author  : Aishwarya Kumar Singh
Version : 4.0.0

Training Service
=========================================================
"""

from __future__ import annotations

from pathlib import Path

from config import (
    DATASETS_PATH,
    TRAINED_MODELS_PATH,
)

from src.database.repositories.dataset_repository import (
    dataset_repository,
)

from src.database.repositories.model_repository import (
    model_repository,
)

from src.training.dataset_builder import (
    dataset_builder,
)

from src.training.trainer import (
    trainer,
)


class TrainingService:
    """Training service."""

    # ---------------------------------------------------------
    # Train
    # ---------------------------------------------------------

    def train(
        self,
        dataset_name: str,
        model_name: str,
        version: str,
        epochs: int,
        batch_size: int,
        image_size: int,
        learning_rate: float = 0.01,
        optimizer: str = "auto",
        patience: int = 50,
        workers: int = 8,
        confidence: float = 0.50,
        device: str = "cpu",
        cache: bool = False,
        pretrained: bool = True,
        resume: bool = False,
        save: bool = True,
        plots: bool = True,
        verbose: bool = True,
        base_model: str = "yolov8n.pt",
    ) -> dict:

        dataset = dataset_repository.get_by_name(
            dataset_name
        )

        if dataset is None:

            raise ValueError(
                "Dataset not found."
            )

        dataset_root = (
            Path(DATASETS_PATH)
            / dataset_name
        )

        image_directory = (
            dataset_root
            / "images"
        )

        label_directory = (
            dataset_root
            / "labels"
        )

        if not image_directory.exists():

            raise FileNotFoundError(
                f"{image_directory} does not exist."
            )

        if not label_directory.exists():

            raise FileNotFoundError(
                f"{label_directory} does not exist."
            )

        class_names = self.get_classes(
            dataset["id"]
        )

        if not class_names:

            raise ValueError(
                "Dataset contains no annotations."
            )

        dataset_result = (
            dataset_builder.build(
                image_directory=image_directory,
                label_directory=label_directory,
                output_directory=(
                    dataset_root
                    / "yolo"
                ),
                class_names=class_names,
            )
        )

        if not dataset_result["success"]:

            raise RuntimeError(
                "\n".join(
                    dataset_result["errors"]
                )
            )

        trainer.load_model(
            base_model
        )

        experiment_name = (
            f"{model_name}_{version}"
        )

        training_result = trainer.train(
            data_yaml=dataset_result["yaml"],
            epochs=epochs,
            image_size=image_size,
            batch_size=batch_size,
            learning_rate=learning_rate,
            optimizer=optimizer,
            patience=patience,
            workers=workers,
            device=device,
            cache=cache,
            pretrained=pretrained,
            resume=resume,
            save=save,
            plots=plots,
            verbose=verbose,
            experiment_name=experiment_name,
        )

        validation = trainer.validate(
            dataset_result["yaml"]
        )

        best_weights = (
            trainer.get_best_weights(
                experiment_name
            )
        )

        last_weights = (
            trainer.get_last_weights(
                experiment_name
            )
        )
        
        metrics = {
            "precision": validation.get(
                "precision",
                0.0,
            ),
            "recall": validation.get(
                "recall",
                0.0,
            ),
            "mAP50": validation.get(
                "mAP50",
                0.0,
            ),
            "mAP50_95": validation.get(
                "mAP50_95",
                0.0,
            ),
            "epochs": epochs,
            "batch_size": batch_size,
            "image_size": image_size,
            "learning_rate": learning_rate,
            "optimizer": optimizer,
        }

        model_repository.create(

            name=model_name,

            version=version,

            model_path=str(
                best_weights
            ),

            metrics=metrics,

        )

        plots_directory = (
            Path(TRAINED_MODELS_PATH)
            / experiment_name
        )

        plot_files = []

        if plots_directory.exists():

            for extension in (
                "*.png",
                "*.jpg",
                "*.jpeg",
            ):

                plot_files.extend(
                    sorted(
                        plots_directory.glob(
                            extension
                        )
                    )
                )

        summary = {
            "dataset": dataset_name,
            "classes": class_names,
            "base_model": base_model,
            "experiment": experiment_name,
            "epochs": epochs,
            "batch_size": batch_size,
            "image_size": image_size,
            "optimizer": optimizer,
            "learning_rate": learning_rate,
            "device": device,
            "workers": workers,
            "cache": cache,
            "resume": resume,
            "pretrained": pretrained,
        }

        return {

            "status": "completed",

            "epochs": epochs,

            "precision": metrics[
                "precision"
            ],

            "recall": metrics[
                "recall"
            ],

            "mAP50": metrics[
                "mAP50"
            ],

            "mAP50_95": metrics[
                "mAP50_95"
            ],

            "best_weights": str(
                best_weights
            ),

            "last_weights": str(
                last_weights
            ),

            "model_directory":
            training_result[
                "model_directory"
            ],

            "plots": [
                str(plot)
                for plot in plot_files
            ],

            "summary": summary,

            "logs": (
                "Training completed "
                "successfully."
            ),

        }

    # ---------------------------------------------------------
    # Dataset Classes
    # ---------------------------------------------------------

    def get_classes(
        self,
        dataset_id: int,
    ):

        from src.services.annotation_service import (
            annotation_service,
        )

        return (
            annotation_service.get_classes(
                dataset_id
            )
        )

    # ---------------------------------------------------------
    # History
    # ---------------------------------------------------------

    def get_training_history(
        self,
    ):

        return (
            model_repository.get_training_history()
        )

    # ---------------------------------------------------------
    # Latest Model
    # ---------------------------------------------------------

    def latest(
        self,
    ):

        history = (
            self.get_training_history()
        )

        if history:

            return history[0]

        return None
    
        # ---------------------------------------------------------
    # Statistics
    # ---------------------------------------------------------

    def statistics(
        self,
    ) -> dict:
        """
        Return overall training statistics.
        """

        return model_repository.get_statistics()

    # ---------------------------------------------------------
    # Model Information
    # ---------------------------------------------------------

    def get_model(
        self,
        model_id: int,
    ):
        """
        Get a trained model by ID.
        """

        return model_repository.get_by_id(
            model_id
        )

    def get_all_models(
        self,
    ):
        """
        Return all trained models.
        """

        return model_repository.get_all()

    # ---------------------------------------------------------
    # Delete Model
    # ---------------------------------------------------------

    def delete_model(
        self,
        model_id: int,
    ) -> bool:
        """
        Delete a trained model.
        """

        model = self.get_model(
            model_id
        )

        if model is None:

            raise ValueError(
                "Model not found."
            )

        model_path = Path(
            model["model_path"]
        )

        try:

            if model_path.exists():

                model_path.unlink()

        except Exception:

            pass

        return model_repository.delete(
            model_id
        )

    # ---------------------------------------------------------
    # Export
    # ---------------------------------------------------------

    def export_model(
        self,
        weights_path: str | Path,
        export_format: str = "onnx",
    ) -> str:
        """
        Export a trained YOLO model.
        """

        trainer.load_weights(
            weights_path
        )

        return trainer.export(
            format=export_format
        )

    # ---------------------------------------------------------
    # Benchmark
    # ---------------------------------------------------------

    def benchmark(
        self,
        weights_path: str | Path,
        image_path: str | Path,
    ) -> dict:
        """
        Benchmark a trained model.
        """

        trainer.load_weights(
            weights_path
        )

        return trainer.benchmark(
            image=image_path
        )


training_service = TrainingService()